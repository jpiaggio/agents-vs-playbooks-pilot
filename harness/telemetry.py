"""Normalises per-trial telemetry from four independent sources into one schema.

Sources (in order of authority):
  1. transcript.jsonl  - the CLI's own event stream (Claude: stream-json; Copilot: --output-format json),
                         timestamped on arrival by stamp.py
  2. OTEL              - spans/logs/metrics from the CLI's OpenTelemetry exporter, via the collector
  3. commands.jsonl    - vendor-neutral shim log of every mvn/git/java invocation
  4. resources.jsonl   - container CPU/memory samples (docker stats)

Each source is parsed defensively: event schemas of both CLIs evolve between versions.
Run `python3 -m harness.bench smoke` after upgrading a CLI and check that the
metrics it prints are non-zero; adjust the field mappings below if not.
"""
import glob
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, Iterable, List

from .util import read_json, read_jsonl

EDIT_TOOLS = {"Edit", "Write", "MultiEdit", "NotebookEdit", "edit", "create", "str_replace_editor",
              "write", "apply_patch", "str_replace", "insert"}
SUBAGENT_TOOLS = {"Task", "Agent", "task", "agent", "custom_agent", "invoke_agent"}


def _sum_usage(u: Dict, acc: Counter) -> None:
    for src, dst in (("input_tokens", "input_tokens"), ("output_tokens", "output_tokens"),
                     ("cache_read_input_tokens", "cache_read_tokens"),
                     ("cache_creation_input_tokens", "cache_write_tokens")):
        acc[dst] += int(u.get(src) or 0)


# ---------------------------------------------------------------- Claude Code stream-json
def parse_claude(events: List[Dict]) -> Dict:
    t0 = events[0]["_ts"] if events else None
    usage, tools, by_agent = Counter(), Counter(), defaultdict(Counter)
    seen_msgs, subagents, first_edit, result = set(), [], None, {}
    tool_owner = {}  # tool_use_id -> subagent name, for attributing nested calls
    for e in events:
        typ = e.get("type")
        if typ == "assistant":
            msg = e.get("message", {})
            owner = tool_owner.get(e.get("parent_tool_use_id"), "main") if e.get("parent_tool_use_id") else "main"
            mid = msg.get("id")
            if mid and mid not in seen_msgs:          # one API response may span several events
                seen_msgs.add(mid)
                _sum_usage(msg.get("usage", {}), usage)
                by_agent[owner]["llm_calls"] += 1
            for block in msg.get("content", []) or []:
                if block.get("type") != "tool_use":
                    continue
                name = block.get("name", "?")
                tools[name] += 1
                by_agent[owner]["tool_calls"] += 1
                if name in SUBAGENT_TOOLS:
                    sub = (block.get("input") or {}).get("subagent_type", "general")
                    subagents.append(sub)
                    tool_owner[block.get("id")] = sub
                if name in EDIT_TOOLS and first_edit is None and t0:
                    first_edit = e["_ts"] - t0
        elif typ == "result":
            result = e
    model_usage = result.get("modelUsage") or {}
    return {
        "source": "claude-stream-json",
        "cost_usd": result.get("total_cost_usd"),
        "num_turns": result.get("num_turns"),
        "duration_api_ms": result.get("duration_api_ms"),
        "is_error": result.get("is_error"),
        "result_subtype": result.get("subtype"),
        # result.usage covers the main thread only in some versions; prefer summed per-message usage
        "tokens": dict(usage),
        "models": sorted(model_usage.keys()),
        "llm_calls": len(seen_msgs),
        "tool_calls": sum(tools.values()),
        "tool_calls_by_name": dict(tools),
        "subagent_invocations": len(subagents),
        "subagents": dict(Counter(subagents)),
        "per_agent": {k: dict(v) for k, v in by_agent.items()},
        "time_to_first_edit_s": first_edit,
    }


# ---------------------------------------------------------------- Copilot CLI JSONL
def _walk(o, path=()):
    if isinstance(o, dict):
        for k, v in o.items():
            yield path + (k,), v
            yield from _walk(v, path + (k,))
    elif isinstance(o, list):
        for v in o:
            yield from _walk(v, path)


def parse_copilot(events: List[Dict]) -> Dict:
    """Schema-tolerant: counts event types, tool executions and token fields wherever they appear."""
    t0 = events[0]["_ts"] if events else None
    types, tools, subagents = Counter(), Counter(), []
    usage, first_edit, nano_aiu = Counter(), None, None
    for e in events:
        typ = str(e.get("type", e.get("event", "?")))
        types[typ] += 1
        low = typ.lower()
        # Streaming fragments (assistant.tool_call_delta etc.) repeat one call many times: skip them.
        if "delta" in low or e.get("ephemeral"):
            continue
        if low == "session.usage_checkpoint":
            # Cumulative session cost in nano AI units. Its prompt_tokens field is cache diagnostics
            # for a single request, not usage, so token fields here are deliberately not summed.
            v = (e.get("data") or {}).get("totalNanoAiu")
            if isinstance(v, (int, float)):
                nano_aiu = max(nano_aiu or 0, v)
            continue
        if "tool" in low and any(s in low for s in ("start", "request", "call", "execution_start")):
            data = e.get("data", e)
            name = data.get("toolName") or data.get("tool_name") or data.get("name") or data.get("tool") or "?"
            tools[name] += 1
            if name in SUBAGENT_TOOLS or "agent" in str(name).lower():
                args = data.get("arguments") or data.get("input") or {}
                subagents.append(args.get("agent_type") or args.get("agent") or args.get("name") or name
                                 if isinstance(args, dict) else name)
            if name in EDIT_TOOLS and first_edit is None and t0:
                first_edit = e["_ts"] - t0
        if "usage" in low or "assistant" in low or "result" in low:
            for path, v in _walk(e):
                k = path[-1]
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    if k in ("inputTokens", "input_tokens", "promptTokens", "prompt_tokens"):
                        usage["input_tokens"] += int(v)
                    elif k in ("outputTokens", "output_tokens", "completionTokens", "completion_tokens"):
                        usage["output_tokens"] += int(v)
                    elif k in ("cacheReadTokens", "cache_read_tokens", "cachedTokens"):
                        usage["cache_read_tokens"] += int(v)
                    elif k in ("premiumRequests", "premium_requests", "aiCredits", "ai_credits"):
                        usage["premium_requests"] += float(v)
    return {
        "source": "copilot-jsonl",
        "event_types": dict(types),
        "tokens": dict(usage),
        "ai_units": nano_aiu / 1e9 if nano_aiu is not None else None,
        "tool_calls": sum(tools.values()),
        "tool_calls_by_name": dict(tools),
        "subagent_invocations": len(subagents),
        "subagents": dict(Counter(map(str, subagents))),
        "time_to_first_edit_s": first_edit,
    }


# ---------------------------------------------------------------- OpenTelemetry (OTLP JSON files)
def _attrs(lst) -> Dict:
    out = {}
    for a in lst or []:
        v = a.get("value", {})
        out[a["key"]] = next(iter(v.values()), None) if v else None
    return out


def load_otel(otel_dir: Path) -> Dict[str, Dict[str, list]]:
    """Index the collector's files by bench.trial_id -> {'spans': [...], 'logs': [...]}."""
    idx: Dict[str, Dict[str, list]] = defaultdict(lambda: {"spans": [], "logs": []})
    for fname in glob.glob(str(otel_dir / "traces*.jsonl")):
        for batch in read_jsonl(Path(fname)):
            for rs in batch.get("resourceSpans", []):
                tid = _attrs(rs.get("resource", {}).get("attributes")).get("bench.trial_id")
                if not tid:
                    continue
                for ss in rs.get("scopeSpans", []):
                    for s in ss.get("spans", []):
                        idx[tid]["spans"].append({"name": s.get("name"), "start": int(s.get("startTimeUnixNano", 0)),
                                                  "end": int(s.get("endTimeUnixNano", 0)), "attrs": _attrs(s.get("attributes"))})
    for fname in glob.glob(str(otel_dir / "logs*.jsonl")):
        for batch in read_jsonl(Path(fname)):
            for rl in batch.get("resourceLogs", []):
                tid = _attrs(rl.get("resource", {}).get("attributes")).get("bench.trial_id")
                if not tid:
                    continue
                for sl in rl.get("scopeLogs", []):
                    for r in sl.get("logRecords", []):
                        a = _attrs(r.get("attributes"))
                        a["_body"] = (r.get("body") or {}).get("stringValue")
                        a["_ts"] = int(r.get("timeUnixNano") or r.get("observedTimeUnixNano") or 0)
                        idx[tid]["logs"].append(a)
    return idx


def _num(v) -> float:
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def summarize_otel(d: Dict[str, list]) -> Dict:
    usage, tools, ops, agents = Counter(), Counter(), Counter(), Counter()
    cost = 0.0
    # GenAI semantic conventions (Copilot; Claude Code enhanced-telemetry spans).
    # invoke_agent spans repeat the usage of the chat spans beneath them, so count usage on chat
    # (leaf model-call) spans only; fall back to every span if a harness emits no chat spans.
    def _op(s):
        return str(s["attrs"].get("gen_ai.operation.name") or s["name"]).split(" ")[0]
    has_chat = any(_op(s) == "chat" for s in d["spans"])
    for s in d["spans"]:
        a = s["attrs"]
        op = _op(s)
        ops[op] += 1
        if not has_chat or op == "chat":
            usage["input_tokens"] += _num(a.get("gen_ai.usage.input_tokens"))
            usage["output_tokens"] += _num(a.get("gen_ai.usage.output_tokens"))
            usage["cache_read_tokens"] += _num(a.get("gen_ai.usage.cache_read_input_tokens") or a.get("gen_ai.usage.cache_read.input_tokens"))
            usage["cache_write_tokens"] += _num(a.get("gen_ai.usage.cache_creation_input_tokens") or a.get("gen_ai.usage.cache_write.input_tokens"))
        if a.get("gen_ai.tool.name"):
            tools[a["gen_ai.tool.name"]] += 1
        if a.get("gen_ai.agent.name") and str(op).startswith("invoke_agent"):
            agents[a["gen_ai.agent.name"]] += 1
    # Claude Code log events
    for r in d["logs"]:
        ev = r.get("event.name") or r.get("_body") or ""
        if ev.endswith("api_request"):
            ops["api_request"] += 1
            cost += _num(r.get("cost_usd"))
            usage["claude_input_tokens"] += _num(r.get("input_tokens"))
            usage["claude_output_tokens"] += _num(r.get("output_tokens"))
            usage["claude_cache_read_tokens"] += _num(r.get("cache_read_tokens"))
            usage["claude_cache_write_tokens"] += _num(r.get("cache_creation_tokens"))
        elif ev.endswith("tool_result"):
            tools[r.get("tool_name", "?")] += 1
            if str(r.get("success")).lower() == "false":
                tools["_failed"] += 1
        elif ev.endswith("api_error"):
            ops["api_error"] += 1
    return {"spans": len(d["spans"]), "log_records": len(d["logs"]), "operations": dict(ops),
            "tokens": {k: int(v) for k, v in usage.items() if v}, "cost_usd": round(cost, 6) if cost else None,
            "tool_calls_by_name": dict(tools), "subagents": dict(agents)}


# ---------------------------------------------------------------- shims + resources
def summarize_commands(rows: Iterable[Dict], agent_start: float) -> Dict:
    rows = [r for r in rows if r.get("phase", "agent") == "agent"]
    mvn = [r for r in rows if r["tool"] == "mvn"]
    tests = [r for r in mvn if any(a == "test" or a.endswith(":test") or a == "verify" for a in r["argv"])]
    green = [r for r in tests if r["exit_code"] == 0]
    first_green = (min(r["ts_ns"] for r in green) / 1e9 - agent_start) if green and agent_start else None
    return {"mvn_invocations": len(mvn), "test_runs": len(tests), "failed_test_runs": len(tests) - len(green),
            "build_time_s": round(sum(r["duration_ms"] for r in mvn) / 1000, 2),
            "git_invocations": len([r for r in rows if r["tool"] == "git"]),
            "full_suite_runs": len([r for r in tests if not any(a.startswith("-Dtest") for a in r["argv"])]),
            "time_to_first_green_test_s": round(first_green, 2) if first_green is not None else None}


def summarize_resources(rows: List[Dict]) -> Dict:
    def mem_mb(s):
        s = str(s).split("/")[0].strip()
        for unit, f in (("GiB", 1024), ("MiB", 1), ("KiB", 1 / 1024), ("GB", 1000), ("MB", 1), ("kB", 1 / 1000)):
            if s.endswith(unit):
                return float(s[: -len(unit)]) * f
        return 0.0
    cpu = [float(str(r.get("CPUPerc", "0")).rstrip("%") or 0) for r in rows]
    mem = [mem_mb(r.get("MemUsage", "0MiB")) for r in rows]
    return {"samples": len(rows), "cpu_pct_mean": round(sum(cpu) / len(cpu), 1) if cpu else None,
            "cpu_pct_max": max(cpu) if cpu else None, "mem_mb_max": round(max(mem), 1) if mem else None}



# ---------------------------------------------------------------- hooks, test results, egress
def summarize_hooks(rows: List[Dict], agent_start: float) -> Dict:
    """Claude Code hook log: exact sub-agent lifetimes, tool timing, compactions, snapshots."""
    if not rows:
        return {"events": 0}
    ev = Counter(r.get("event") for r in rows)
    pre = {r["tool_use_id"]: r for r in rows if r.get("event") == "PreToolUse" and r.get("tool_use_id")}
    tool_s, tool_n, by_agent = Counter(), Counter(), Counter()
    for r in rows:
        if r.get("event") in ("PostToolUse", "PostToolUseFailure") and r.get("tool_use_id") in pre:
            dt = r["ts"] - pre[r["tool_use_id"]]["ts"]
            tool_s[r.get("tool_name")] += dt
            tool_n[r.get("tool_name")] += 1
            by_agent[r.get("agent_type") or "main"] += 1
    starts = {r.get("agent_id"): r for r in rows if r.get("event") == "SubagentStart"}
    subagents = []
    for r in rows:
        if r.get("event") == "SubagentStop" and r.get("agent_id") in starts:
            s0 = starts[r["agent_id"]]
            subagents.append({"agent_id": r["agent_id"], "type": s0.get("agent_type") or r.get("agent_type"),
                              "start_s": round(s0["ts"] - agent_start, 2) if agent_start else None,
                              "duration_s": round(r["ts"] - s0["ts"], 2),
                              "tool_calls": sum(1 for x in rows if x.get("agent_id") == r["agent_id"]
                                                and x.get("event") in ("PostToolUse", "PostToolUseFailure"))})
    snaps = [r["snapshot"] for r in rows if isinstance(r.get("snapshot"), dict)]
    return {
        "events": len(rows), "by_event": dict(ev),
        "tool_failures": ev.get("PostToolUseFailure", 0),
        "compactions": ev.get("PreCompact", 0),
        "compaction_triggers": dict(Counter(r.get("trigger") for r in rows if r.get("event") == "PreCompact")),
        "tool_time_s": {k: round(v, 2) for k, v in tool_s.items()}, "tool_calls_timed": dict(tool_n),
        "tool_calls_by_agent_type": dict(by_agent),
        "subagents": subagents,
        "subagent_time_s": round(sum(x["duration_s"] for x in subagents), 2),
        "snapshots": sum(1 for x in snaps if x.get("changed")),
        "snapshot_overhead_s": round(sum(x.get("snapshot_ms", 0) for x in snaps) / 1000, 2),
    }


def summarize_tests(rows: List[Dict], agent_start: float) -> Dict:
    """Per-run test results from the mvn shim: the red -> green trajectory of the agent."""
    rows = sorted((r for r in rows if r.get("phase", "agent") == "agent"), key=lambda r: r["ts_ns"])
    if not rows:
        return {"runs": 0}
    rel = lambda r: round(r["ts_ns"] / 1e9 - agent_start, 2) if agent_start else None
    green = [r for r in rows if r["exit_code"] == 0 and r.get("tests", 0) > 0 and not (r.get("failures") or r.get("errors"))]
    failing = {f["test"] for r in rows for f in r.get("failed", [])}
    last = rows[-1]
    return {
        "runs": len(rows),
        "build_errors": sum(1 for r in rows if r.get("compile_or_build_error")),
        "runs_with_failures": sum(1 for r in rows if (r.get("failures") or r.get("errors"))),
        "first_all_green_s": rel(green[0]) if green else None,
        "distinct_failing_tests": len(failing),
        "max_tests_in_a_run": max(r.get("tests", 0) for r in rows),
        "last_run": {k: last.get(k) for k in ("tests", "failures", "errors", "exit_code")} | {"t_s": rel(last)},
        "trajectory": [{"t_s": rel(r), "tests": r.get("tests"), "fail": (r.get("failures") or 0) + (r.get("errors") or 0),
                        "exit": r["exit_code"]} for r in rows],
    }


def load_egress(path: Path) -> Dict[str, List[Dict]]:
    idx = defaultdict(list)
    for r in read_jsonl(path):
        idx[r.get("trial_id") or "_unattributed"].append(r)
    return idx


def summarize_egress(rows: List[Dict]) -> Dict:
    denied = [r for r in rows if not r.get("allowed")]
    return {"connections": len(rows), "denied": len(denied),
            "hosts": dict(Counter(r.get("host") for r in rows)),
            "denied_hosts": dict(Counter(r.get("host") for r in denied)),
            "bytes_up": sum(r.get("bytes_up", 0) for r in rows), "bytes_down": sum(r.get("bytes_down", 0) for r in rows)}


def collect_trial(trial_dir: Path, otel_index: Dict, egress_index: Dict = None) -> Dict:
    out = trial_dir / "out"
    meta = read_json(trial_dir / "trial.json", {})
    events = read_jsonl(out / "transcript.jsonl")
    try:
        start = float((out / "agent_start").read_text())
        end = float((out / "agent_end").read_text())
    except (FileNotFoundError, ValueError):
        start = end = None
    transcript = parse_claude(events) if meta.get("adapter") == "claude_code" else parse_copilot(events)
    otel = summarize_otel(otel_index.get(meta.get("trial_id"), {"spans": [], "logs": []}))
    m = {
        "trial_id": meta.get("trial_id"),
        "wall_s": round(end - start, 2) if start and end else None,
        "agent_exit": meta.get("agent_exit"),
        "timed_out": meta.get("agent_exit") == 124,
        "transcript": transcript,
        "otel": otel,
        "commands": summarize_commands(read_jsonl(out / "commands.jsonl"), start),
        "resources": summarize_resources(read_jsonl(trial_dir / "resources.jsonl")),
        "hooks": summarize_hooks(read_jsonl(out / "hooks.jsonl"), start),
        "tests": summarize_tests(read_jsonl(out / "test_results.jsonl"), start),
    }
    if egress_index is not None:
        m["egress"] = summarize_egress(egress_index.get(meta.get("trial_id"), []))
    # Headline, harness-comparable numbers (transcript first, OTEL as fallback).
    tok = transcript.get("tokens") or {}
    ot = otel.get("tokens") or {}
    m["headline"] = {
        "input_tokens": tok.get("input_tokens") or ot.get("input_tokens") or ot.get("claude_input_tokens"),
        "output_tokens": tok.get("output_tokens") or ot.get("output_tokens") or ot.get("claude_output_tokens"),
        "cache_read_tokens": tok.get("cache_read_tokens") or ot.get("cache_read_tokens") or ot.get("claude_cache_read_tokens"),
        "cache_write_tokens": tok.get("cache_write_tokens") or ot.get("cache_write_tokens") or ot.get("claude_cache_write_tokens"),
        "cost_usd": transcript.get("cost_usd") or otel.get("cost_usd"),
        "premium_requests": tok.get("premium_requests"),
        "ai_units": transcript.get("ai_units"),
        "tool_calls": transcript.get("tool_calls") or sum(v for k, v in otel["tool_calls_by_name"].items() if k != "_failed"),
        "subagent_invocations": transcript.get("subagent_invocations") or sum(otel["subagents"].values()),
        "time_to_first_edit_s": transcript.get("time_to_first_edit_s"),
        "time_to_first_green_test_s": m["commands"]["time_to_first_green_test_s"],
        "test_runs": m["commands"]["test_runs"],
        "build_time_s": m["commands"]["build_time_s"],
        "tool_failures": m["hooks"].get("tool_failures"),
        "compactions": m["hooks"].get("compactions"),
        "subagent_time_s": m["hooks"].get("subagent_time_s"),
        "snapshots": m["hooks"].get("snapshots"),
        "test_runs_with_failures": m["tests"].get("runs_with_failures"),
        "build_errors": m["tests"].get("build_errors"),
        "first_all_green_s": m["tests"].get("first_all_green_s"),
        "egress_denied": (m.get("egress") or {}).get("denied"),
    }
    # Anthropic reports input_tokens EXCLUDING cached tokens; total context processed is the sum.
    # Use total_input_tokens for cross-harness comparison (verify Copilot's convention in a smoke run:
    # if its input_tokens already include cached tokens, set INPUT_INCLUDES_CACHE for that adapter).
    h = m["headline"]
    if meta.get("adapter") == "claude_code":
        h["total_input_tokens"] = sum(int(h.get(k) or 0) for k in ("input_tokens", "cache_read_tokens", "cache_write_tokens"))
    else:
        h["total_input_tokens"] = h.get("input_tokens")
    return m
