"""Agent adapters: turn (harness config, condition, trial) into a container command + env.

Both adapters get the *same* prompt text and equivalent restrictions:
  - all file/shell tools auto-approved (sandboxed container)
  - no web fetch/search, no curl/wget, no MCP servers (prevents fetching upstream code)
  - same model id where possible, same reasoning effort, same wall-clock limit
Verify flags against the pinned CLI versions with `bench smoke` before a real run.
"""
import os
import shlex
from typing import Dict, List

PROMPT_FOOTER = (
    "\n\n---\nYou are working autonomously in a sandboxed checkout of this repository. "
    "Nobody will answer questions: make reasonable decisions, complete the task end-to-end, "
    "and finish with a short summary of what you changed and how you verified it. "
    "Maven runs in quiet mode: it prints only warnings, errors and test failures, so a build "
    "with no output and exit code 0 succeeded."
)

NO_NETWORK_SHELL = ["curl", "wget"]

# Applied to the agent container only (not the oracle). Quiet Maven cuts the tokens agents spend
# re-reading build logs; failures and test errors are still printed. Same for every condition.
# -o: the trial network has no internet (egress proxy only reaches the model API), and the Maven
# cache is pre-warmed, so Maven must not try to resolve anything remotely.
AGENT_ENV = {"MAVEN_ARGS": "-q -o"}

# Claude Code hooks (lifecycle telemetry + workspace snapshots), loaded with --settings from
# /bench/in so they live outside the workspace and are identical in every condition.
HOOK_EVENTS_WITH_MATCHER = ["PreToolUse", "PostToolUse", "PostToolUseFailure"]
HOOK_EVENTS = ["SubagentStart", "SubagentStop", "PreCompact", "PostCompact",
               "SessionStart", "SessionEnd", "Stop", "Notification"]


def claude_hook_settings() -> dict:
    h = {"type": "command", "command": "python3 /bench/in/bench_hook.py", "timeout": 60}
    hooks = {e: [{"matcher": "*", "hooks": [h]}] for e in HOOK_EVENTS_WITH_MATCHER}
    hooks.update({e: [{"hooks": [h]}] for e in HOOK_EVENTS})
    return {"hooks": hooks}


def otel_env(trial: dict, endpoint: str) -> Dict[str, str]:
    attrs = ",".join(f"bench.{k}={trial[k]}" for k in ("trial_id", "harness", "condition", "task", "rep"))
    return {**AGENT_ENV,
        "OTEL_EXPORTER_OTLP_ENDPOINT": endpoint,
        "OTEL_EXPORTER_OTLP_PROTOCOL": "http/protobuf",
        "OTEL_RESOURCE_ATTRIBUTES": attrs,
    }


class ClaudeCode:
    kind = "claude"
    secrets = ["ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN", "ANTHROPIC_BASE_URL"]

    def __init__(self, cfg: dict, limits: dict):
        self.cfg, self.limits = cfg, limits

    def env(self, trial: dict, endpoint: str) -> Dict[str, str]:
        e = otel_env(trial, endpoint)
        e.update({
            "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
            "OTEL_METRICS_EXPORTER": "otlp",
            "OTEL_LOGS_EXPORTER": "otlp",
            "OTEL_TRACES_EXPORTER": "otlp",
            "CLAUDE_CODE_ENHANCED_TELEMETRY_BETA": "1",  # spans per LLM call / tool call (beta)
            "OTEL_LOG_USER_PROMPTS": "1",
            "OTEL_LOG_TOOL_DETAILS": "1",
            "OTEL_METRIC_EXPORT_INTERVAL": "5000",
            "OTEL_LOGS_EXPORT_INTERVAL": "2000",
            "DISABLE_AUTOUPDATER": "1",
            "OTEL_SERVICE_NAME": "claude-code",
        })
        return e

    def argv(self, condition: dict) -> List[str]:
        a = ["claude", "-p", '"$PROMPT"',
             "--output-format", "stream-json", "--verbose",
             "--model", self.cfg["model"],
             "--dangerously-skip-permissions",
             "--strict-mcp-config",
             "--settings", "/bench/in/hooks.json",
             "--max-budget-usd", str(self.limits.get("max_budget_usd", 10)),
             "--disallowedTools", "WebFetch", "WebSearch",
             *[f"Bash({c}:*)" for c in NO_NETWORK_SHELL]]
        if self.cfg.get("effort"):
            a += ["--effort", self.cfg["effort"]]
        if condition.get("architecture") == "multi":
            a += ["--agent", "orchestrator"]
        return a + self.cfg.get("extra_args", [])


class CopilotCLI:
    kind = "copilot"
    secrets = ["COPILOT_GITHUB_TOKEN", "GH_TOKEN", "GITHUB_TOKEN"]

    def __init__(self, cfg: dict, limits: dict):
        self.cfg, self.limits = cfg, limits

    def env(self, trial: dict, endpoint: str) -> Dict[str, str]:
        e = otel_env(trial, endpoint)
        e.update({
            "COPILOT_OTEL_ENABLED": "true",
            "OTEL_INSTRUMENTATION_GENAI_CAPTURE_CONTENT": "SPAN_ONLY",
            "OTEL_SERVICE_NAME": "github-copilot",
        })
        return e

    def argv(self, condition: dict) -> List[str]:
        a = ["copilot", "-p", '"$PROMPT"',
             "--output-format", "json",
             "--model", self.cfg["model"],
             "--allow-all-tools", "--allow-all-paths",
             "--disable-builtin-mcps",
             "--no-ask-user", "--no-auto-update",
             "--log-dir", "/bench/out/copilot-logs", "--log-level", "debug",
             "--share", "/bench/out/copilot-session.md"]
        for c in NO_NETWORK_SHELL:
            a += ["--deny-tool", f"shell({c}:*)"]
        if self.cfg.get("effort"):
            a += ["--reasoning-effort", self.cfg["effort"]]
        if condition.get("architecture") == "multi":
            a += ["--agent", "orchestrator"]
        return a + self.cfg.get("extra_args", [])


ADAPTERS = {"claude_code": ClaudeCode, "copilot_cli": CopilotCLI}


def make(harness_cfg: dict, limits: dict):
    return ADAPTERS[harness_cfg["adapter"]](harness_cfg, limits)


def run_script(adapter, condition: dict, wall_minutes: int) -> str:
    """Shell script executed inside the trial container."""
    cmd = " ".join(x if x.startswith('"$') else shlex.quote(x) for x in adapter.argv(condition))
    return f"""#!/usr/bin/env bash
set -u
cd /workspace
PROMPT="$(cat /bench/in/prompt.md)"
date +%s.%N > /bench/out/agent_start
timeout --signal=TERM --kill-after=30 {int(wall_minutes * 60)} {cmd} \\
  2> /bench/out/agent.stderr | python3 -u /bench/in/stamp.py > /bench/out/transcript.jsonl
rc=${{PIPESTATUS[0]}}
date +%s.%N > /bench/out/agent_end
echo $rc > /bench/out/agent_exit
# Per-session transcripts written by the CLI itself (Claude: includes one file per sub-agent).
if [ -d "$HOME/.claude/projects" ]; then cp -r "$HOME/.claude/projects" /bench/out/sessions 2>/dev/null; fi
"""


STAMP_PY = r'''import json, sys, time
# Adds a wall-clock timestamp to every JSONL event (stream-json has none).
for line in sys.stdin:
    t = time.time()
    line = line.rstrip("\n")
    if not line:
        continue
    try:
        obj = json.loads(line)
        if not isinstance(obj, dict):
            obj = {"_value": obj}
    except ValueError:
        obj = {"_raw": line}
    obj["_ts"] = t
    sys.stdout.write(json.dumps(obj) + "\n")
    sys.stdout.flush()
'''


def passthrough_secrets(adapter) -> Dict[str, str]:
    # Surrounding whitespace/newlines from copy-paste are stripped (they break HTTP headers).
    return {k: os.environ[k].strip() for k in adapter.secrets if os.environ.get(k, "").strip()}


def _malformed(value: str) -> bool:
    """True if a credential can't be sent as an HTTP header: inner spaces, quotes, non-ASCII (e.g. smart quotes, '…')."""
    return any(not (33 <= ord(c) <= 126) or c in "'\"<>" for c in value)


AUTH_HELP = {
    "claude": "export ANTHROPIC_API_KEY='sk-ant-...'   (or CLAUDE_CODE_OAUTH_TOKEN from `claude setup-token`)",
    "copilot": "export COPILOT_GITHUB_TOKEN='github_pat_...'   (fine-grained PAT with the 'Copilot Requests' permission)",
}


def preflight(adapter) -> None:
    """Fail fast, before any container starts, if this harness has no credential in the environment."""
    if not passthrough_secrets(adapter):
        raise SystemExit(
            f"[preflight] No credential for the '{adapter.kind}' harness in this terminal "
            f"(looked for: {', '.join(adapter.secrets)}).\n"
            f"  Fix: {AUTH_HELP[adapter.kind]}\n"
            f"  Or load the project .env:  set -a; source .env; set +a\n"
            f"  Credentials are per terminal: export them in the same terminal that runs the harness.")
    bad = [k for k, v in passthrough_secrets(adapter).items() if _malformed(v)]
    if bad:
        raise SystemExit(
            f"[preflight] {', '.join(bad)} contains characters that cannot be sent in an HTTP header "
            f"(a space, quote, line break or non-ASCII character such as a curly quote or '…'): it was "
            f"probably mangled by copy-paste. Re-copy the token from GitHub and export it with plain single quotes:\n"
            f"  {AUTH_HELP[adapter.kind]}")
