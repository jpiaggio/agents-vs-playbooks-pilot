"""Claude Code hook: lifecycle telemetry + workspace snapshots. Runs inside the trial container.

Installed via `claude --settings /bench/in/hooks.json` (outside the workspace, so the agent never
sees it, and identical in every condition). For every hook event it appends one line to
/bench/out/hooks.jsonl: event, timestamp, which (sub-)agent fired it, tool name/target, and for
compaction the trigger. After every tool call that can change files (and at session end) it
snapshots the working tree with a private git index and, when the tree changed, writes the diff
against `bench-start` to /bench/out/snapshots/NNNN.patch. That lets any point of a trial be
replayed and graded offline (progress curves, partial credit at timeout, sub-agent overwrites).

Must never break the agent: prints nothing, always exits 0, swallows every error.
"""
import json
import os
import subprocess
import sys
import time

OUT = os.environ.get("BENCH_OUT", "/bench/out")
GIT = "/usr/bin/git"                       # real git: keep snapshots out of the command shim log
SNAP_INDEX = "/tmp/bench-snapshot.index"   # private index: never touches the agent's staging area
STATE = "/tmp/bench-snapshot.state"
MUTATING = {"Edit", "Write", "MultiEdit", "NotebookEdit", "Bash"}
CAP = 400


def _short(v):
    if isinstance(v, str):
        return v if len(v) <= CAP else v[:CAP] + f"...[+{len(v) - CAP}]"
    return v


def _size(v):
    try:
        return len(v if isinstance(v, str) else json.dumps(v))
    except (TypeError, ValueError):
        return None


def snapshot(cwd):
    t0 = time.time()
    env = {**os.environ, "GIT_INDEX_FILE": SNAP_INDEX}
    run = lambda *a: subprocess.run([GIT, "-C", cwd, *a], env=env, capture_output=True, text=True, timeout=60)
    run("add", "-A")
    tree = run("write-tree").stdout.strip()
    if not tree:
        return None
    try:
        prev, n = open(STATE).read().split()
        n = int(n)
    except (OSError, ValueError):
        prev, n = "", 0
    snap = {"tree": tree, "changed": tree != prev}
    if snap["changed"]:
        n += 1
        diff = run("diff", "--cached", "--binary", "bench-start").stdout
        os.makedirs(os.path.join(OUT, "snapshots"), exist_ok=True)
        with open(os.path.join(OUT, "snapshots", f"{n:04d}.patch"), "w") as f:
            f.write(diff)
        stat = run("diff", "--cached", "--shortstat", "bench-start").stdout.strip()
        with open(STATE, "w") as f:
            f.write(f"{tree} {n}")
        snap.update({"seq": n, "patch": f"snapshots/{n:04d}.patch", "shortstat": stat})
    snap["snapshot_ms"] = round((time.time() - t0) * 1000, 1)
    return snap


def main():
    ts = time.time()
    try:
        ev = json.load(sys.stdin)
    except ValueError:
        return
    name = ev.get("hook_event_name")
    ti = ev.get("tool_input") if isinstance(ev.get("tool_input"), dict) else {}
    rec = {
        "ts": ts, "event": name, "session_id": ev.get("session_id"),
        "agent_id": ev.get("agent_id"), "agent_type": ev.get("agent_type"),
        "tool_name": ev.get("tool_name"), "tool_use_id": ev.get("tool_use_id"),
        "file_path": ti.get("file_path") or ti.get("notebook_path") or ti.get("path"),
        "command": _short(ti.get("command")),
        "subagent_type": ti.get("subagent_type"),
        "tool_input_chars": _size(ev.get("tool_input")) if "tool_input" in ev else None,
        "tool_response_chars": _size(ev.get("tool_response")) if "tool_response" in ev else None,
        "error": _short(ev.get("error")) if ev.get("error") else None,
        "trigger": ev.get("trigger"), "reason": ev.get("reason"),
        "transcript_path": ev.get("agent_transcript_path") or (ev.get("transcript_path") if name in ("SessionStart", "SessionEnd") else None),
    }
    if (name in ("PostToolUse", "PostToolUseFailure") and ev.get("tool_name") in MUTATING) or name in ("SessionEnd", "Stop"):
        try:
            rec["snapshot"] = snapshot(ev.get("cwd") or "/workspace")
        except Exception as e:  # noqa: BLE001 - telemetry must never break the agent
            rec["snapshot_error"] = str(e)[:200]
    rec = {k: v for k, v in rec.items() if v is not None}
    with open(os.path.join(OUT, "hooks.jsonl"), "a") as f:
        f.write(json.dumps(rec) + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception:  # noqa: BLE001
        pass
    sys.exit(0)
