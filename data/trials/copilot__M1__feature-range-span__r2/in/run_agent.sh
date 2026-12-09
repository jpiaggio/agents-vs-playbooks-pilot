#!/usr/bin/env bash
set -u
cd /workspace
PROMPT="$(cat /bench/in/prompt.md)"
date +%s.%N > /bench/out/agent_start
timeout --signal=TERM --kill-after=30 1200 copilot -p "$PROMPT" --output-format json --model claude-sonnet-5.5 --allow-all-tools --allow-all-paths --disable-builtin-mcps --no-ask-user --no-auto-update --log-dir /bench/out/copilot-logs --log-level debug --share /bench/out/copilot-session.md --deny-tool 'shell(curl:*)' --deny-tool 'shell(wget:*)' --reasoning-effort high --agent orchestrator \
  2> /bench/out/agent.stderr | python3 -u /bench/in/stamp.py > /bench/out/transcript.jsonl
rc=${PIPESTATUS[0]}
date +%s.%N > /bench/out/agent_end
echo $rc > /bench/out/agent_exit
# Per-session transcripts written by the CLI itself (Claude: includes one file per sub-agent).
if [ -d "$HOME/.claude/projects" ]; then cp -r "$HOME/.claude/projects" /bench/out/sessions 2>/dev/null; fi
