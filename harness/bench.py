"""agent-bench CLI.

  python3 -m harness.bench build                      # build the trial image
  python3 -m harness.bench validate [--task T]        # oracle sanity: base fails, reference passes (no agents)
  python3 -m harness.bench smoke --harness claude --condition M1   # 1 cheap trial + telemetry check
  python3 -m harness.bench run [--harness H] [--condition C] [--task T] [--reps N] [--parallel K] [--dry-run]
  python3 -m harness.bench collect                    # normalise telemetry for all finished trials
  python3 -m harness.bench report                     # aggregate + stats (analysis/analyze.py)
"""
import argparse
import hashlib
import json
import os
import random
import shutil
import subprocess
import sys
import threading
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from . import agents, oracle, telemetry, workspace
from .util import ROOT, all_task_ids, load_experiment, load_task, read_json, write_json

OTEL_ENDPOINT = "http://otel-collector:4318"
EGRESS_PROXY = "egress-proxy:3128"
CONTAMINATION_MARKERS = ["github.com/apache/commons-lang", "raw.githubusercontent.com",
                         "commons-lang3/3.17.0", "commons-lang3-3.17.0.jar", "-sources.jar"]


INFRA_FAILURE_MARKERS = ["No authentication information found", "Invalid API key", "authentication_error",
                         "401 Unauthorized", "credit balance is too low", "rate_limit_error", "quota exceeded",
                         "Not logged in", "Authentication failed", "could not be validated", "does not have \"Copilot Requests\" permission"]


def compose_up():
    """Start the OTEL collector + egress proxy with `docker compose` (plugin) or `docker-compose`."""
    plugin = subprocess.run(["docker", "compose", "version"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
    cmd = ["docker", "compose"] if plugin else ["docker-compose"]
    # An older `bench` network with internet access must be recreated as internal.
    internal = subprocess.run(["docker", "network", "inspect", "-f", "{{.Internal}}", "bench"],
                              capture_output=True, text=True).stdout.strip()
    if internal == "false":
        print("recreating network 'bench' as internal (egress only via the logging proxy)")
        subprocess.run(cmd + ["down"], cwd=ROOT, check=True)
    for d in ("otel", "egress"):
        (ROOT / "results" / d).mkdir(parents=True, exist_ok=True)
    subprocess.run(cmd + ["up", "-d"], cwd=ROOT, check=True)


def results_root(exp) -> Path:
    return ROOT / exp.get("results_dir", "results") / exp["name"]


def trial_id(h, c, t, r) -> str:
    return f"{h}__{c}__{t}__r{r}"


# ------------------------------------------------------------------ build
def cmd_build(args, exp):
    subprocess.run(["docker", "build", "-f", "docker/Dockerfile", "-t", exp["image"],
                    "--build-arg", f"REPO_URL={exp['repo']['url']}",
                    "--build-arg", f"BASE_REF={exp['repo']['base_ref']}", "."], cwd=ROOT, check=True)
    for tool in ("claude --version", "copilot --version", "mvn -v | head -1", "java -version 2>&1 | head -1"):
        v = subprocess.run(["docker", "run", "--rm", exp["image"], "bash", "-c", tool], text=True,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT).stdout.strip()
        print(f"{tool.split()[0]:8s} {v}")
    print("Record these versions in the paper.")


# ------------------------------------------------------------------ validate
def _apply_reference(task, ws, exp):
    if task.get("reference"):
        subprocess.run(["git", "-C", str(ws), "apply", str(task["dir"] / task["reference"])], check=True)
        return task["reference"]
    if task.get("setup", {}).get("patch"):
        subprocess.run(["git", "-C", str(ws), "apply", "-R", str(task["dir"] / task["setup"]["patch"])], check=True)
        return "reverse(setup.patch)"
    if task.get("reference_restore"):
        cache = workspace.repo_cache(exp["repo"]["url"], exp["repo"]["base_commit"])
        for rel in task["reference_restore"]:
            data = subprocess.run(["git", "-C", str(cache), "show", f"{exp['repo']['base_commit']}:{rel}"],
                                  stdout=subprocess.PIPE, check=True).stdout
            (ws / rel).write_bytes(data)
        return "restore upstream file(s)"
    if task.get("oracle", {}).get("review"):
        key = json.loads((task["dir"] / task["oracle"]["review"]["answer_key"]).read_text())
        gold = [{"file": key["file"], "line": d["lines"][0], "severity": d["severity"],
                 "title": d["summary"], "explanation": " ".join(d["keywords"])} for d in key["defects"]]
        (ws / task["oracle"]["review"].get("output", "REVIEW.json")).write_text(json.dumps({"findings": gold}))
        return "gold review"
    return None


def cmd_validate(args, exp):
    root = ROOT / ".work/validate"
    ids = [args.task] if args.task else all_task_ids()
    cond = {"architecture": "single", "playbooks": False}
    rows = []
    for tid in ids:
        task = load_task(tid)
        for variant in ("base", "reference"):
            ws, out = root / tid / variant / "workspace", root / tid / variant / "out"
            shutil.rmtree(out, ignore_errors=True)
            out.mkdir(parents=True)
            workspace.prepare(task, exp, cond, "claude", ws)
            how = "-"
            if variant == "reference":
                how = _apply_reference(task, ws, exp)
                if how is None:
                    rows.append((tid, variant, "SKIP"))
                    print(f"{tid:32s} {variant:9s} SKIP (no reference solution; base check only)", flush=True)
                    continue
            g = oracle.grade(task, exp["image"], ws, out)
            status = "RESOLVED" if g["resolved"] else "unresolved"
            rows.append((tid, variant, status))
            print(f"{tid:32s} {variant:9s} {status:10s} {g['checks']}  [{how}]", flush=True)
    bad = [r for r in rows if (r[1] == "base" and r[2] == "RESOLVED") or (r[1] == "reference" and r[2] == "unresolved")]
    print("\nOracle validation:", "OK" if not bad else f"PROBLEMS in {sorted(set(r[0] for r in bad))}")
    print("Expected: base = unresolved (task is not trivially solved), reference = RESOLVED (task is solvable).")


# ------------------------------------------------------------------ one trial
def _sample_resources(name: str, path: Path, stop: threading.Event):
    with open(path, "a") as f:
        while not stop.wait(5):
            p = subprocess.run(["docker", "stats", "--no-stream", "--format", "{{json .}}", name],
                               text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
            if p.stdout.strip():
                obj = json.loads(p.stdout.strip().splitlines()[0])
                obj["_ts"] = time.time()
                f.write(json.dumps(obj) + "\n")
                f.flush()


def run_trial(exp, harness_name, cond_name, task_id, rep, force=False) -> dict:
    tid = trial_id(harness_name, cond_name, task_id, rep)
    tdir = results_root(exp) / "trials" / tid
    for done in (tdir / "grade.json", tdir / "out" / "grade.json"):   # out/ = trials graded before the fix
        if done.is_file() and not force:
            return read_json(done)
    if tdir.exists():
        shutil.rmtree(tdir)
    ws, out, inp = tdir / "workspace", tdir / "out", tdir / "in"
    for d in (out, inp):
        d.mkdir(parents=True)

    hcfg = exp["harnesses"][harness_name]
    cond = exp["conditions"][cond_name]
    task = load_task(task_id)
    adapter = agents.make(hcfg, exp["limits"])
    agents.preflight(adapter)
    ws_info = workspace.prepare(task, exp, cond, adapter.kind, ws)

    prompt = (task["dir"] / task.get("prompt", "prompt.md")).read_text() + agents.PROMPT_FOOTER
    (inp / "prompt.md").write_text(prompt)
    (inp / "stamp.py").write_text(agents.STAMP_PY)
    (inp / "run_agent.sh").write_text(agents.run_script(adapter, cond, exp["limits"]["wall_clock_minutes"]))
    if adapter.kind == "claude":
        write_json(inp / "hooks.json", agents.claude_hook_settings())
        shutil.copy(ROOT / "harness/hooks/bench_hook.py", inp / "bench_hook.py")

    meta = {"trial_id": tid, "harness": harness_name, "adapter": hcfg["adapter"], "model": hcfg["model"],
            "effort": hcfg.get("effort"), "condition": cond_name, **cond, "task": task_id,
            "scenario": task["scenario"], "difficulty": task.get("difficulty"), "rep": rep,
            "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(), "workspace": ws_info,
            "image": exp["image"], "started_at": time.time()}
    write_json(tdir / "trial.json", meta)

    trial_env = adapter.env({"trial_id": tid, "harness": harness_name, "condition": cond_name,
                             "task": task_id, "rep": rep}, OTEL_ENDPOINT)
    trial_env["BENCH_OUT"] = "/bench/out"
    # The only route out of the internal `bench` network; the trial id in the proxy credentials
    # attributes every connection attempt in results/egress/egress.jsonl to this trial.
    proxy = f"http://{tid}:x@{EGRESS_PROXY}"
    for k in ("HTTPS_PROXY", "HTTP_PROXY", "https_proxy", "http_proxy"):
        trial_env[k] = proxy
    trial_env["NO_PROXY"] = trial_env["no_proxy"] = "otel-collector,localhost,127.0.0.1"
    secrets = agents.passthrough_secrets(adapter)
    cname = f"bench-{hashlib.md5(tid.encode()).hexdigest()[:12]}"
    cmd = ["docker", "run", "--rm", "--name", cname, "--network", "bench",
           "--cpus", str(exp["limits"].get("cpus", 4)), "--memory", exp["limits"].get("memory", "8g"),
           "-v", f"{ws}:/workspace", "-v", f"{out}:/bench/out", "-v", f"{inp}:/bench/in:ro"]
    for k, v in trial_env.items():
        cmd += ["-e", f"{k}={v}"]
    for k in secrets:                       # values come from our env, never appear on the command line
        cmd += ["-e", k]
    cmd += [exp["image"], "bash", "/bench/in/run_agent.sh"]

    stop = threading.Event()
    sampler = threading.Thread(target=_sample_resources, args=(cname, tdir / "resources.jsonl", stop), daemon=True)
    sampler.start()
    t0 = time.time()
    p = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       env={**os.environ, **secrets},
                       timeout=exp["limits"]["wall_clock_minutes"] * 60 + 300)
    stop.set()
    (out / "docker.log").write_text(p.stdout[-100000:])
    try:
        meta["agent_exit"] = int((out / "agent_exit").read_text().strip())
    except (FileNotFoundError, ValueError):
        meta["agent_exit"] = p.returncode
    meta["container_wall_s"] = round(time.time() - t0, 2)

    transcript = (out / "transcript.jsonl").read_text(errors="replace") if (out / "transcript.jsonl").exists() else ""
    meta["contamination_flags"] = [m for m in CONTAMINATION_MARKERS if m in transcript]
    write_json(tdir / "trial.json", meta)

    # Infrastructure failures (auth, quota, CLI crash at startup) are not agent failures: record an
    # error instead of a grade so the trial is excluded from analysis and re-run on resume.
    stderr = (out / "agent.stderr").read_text(errors="replace") if (out / "agent.stderr").exists() else ""
    infra = [m for m in INFRA_FAILURE_MARKERS if m.lower() in (stderr + transcript[:5000]).lower()]
    if infra and meta["agent_exit"] != 0:
        raise RuntimeError(f"infrastructure failure, not graded ({', '.join(infra)}); see {out / 'agent.stderr'}")

    g = oracle.grade(task, exp["image"], ws, out)
    write_json(tdir / "grade.json", g)              # canonical location (resume + analysis read it here)
    if not getattr(run_trial, "keep_workspaces", False):
        shutil.rmtree(ws, ignore_errors=True)       # agent.patch + logs are kept; saves disk
    return g


def plan(exp, args):
    hs = [args.harness] if args.harness else list(exp["harnesses"])
    cs = [args.condition] if args.condition else list(exp["conditions"])
    ts = [args.task] if args.task else (exp.get("tasks") or all_task_ids())
    reps = args.reps or exp["repetitions"]
    trials = [(h, c, t, r) for h in hs for c in cs for t in ts for r in range(1, reps + 1)]
    random.Random(exp.get("seed", 0)).shuffle(trials)   # interleave cells over time
    return trials


def cmd_run(args, exp):
    trials = plan(exp, args)
    print(f"{len(trials)} trials planned -> {results_root(exp)}")
    if args.dry_run:
        for t in trials:
            print("  ", trial_id(*t))
        return
    for h in sorted({t[0] for t in trials}):      # check every harness up front, not mid-campaign
        agents.preflight(agents.make(exp["harnesses"][h], exp["limits"]))
    compose_up()
    run_trial.keep_workspaces = args.keep_workspaces
    done = 0
    with ThreadPoolExecutor(max_workers=args.parallel) as pool:
        futs = {pool.submit(run_trial, exp, *t, force=args.force): t for t in trials}
        for f in as_completed(futs):
            done += 1
            t = futs[f]
            try:
                g = f.result()
                status = "RESOLVED" if g.get("resolved") else "unresolved"
            except Exception as e:  # keep the campaign going; the error is recorded
                status = f"ERROR {e}"
                errdir = results_root(exp) / "trials" / trial_id(*t)
                errdir.mkdir(parents=True, exist_ok=True)
                (errdir / "error.txt").write_text(traceback.format_exc())
            print(f"[{done}/{len(trials)}] {trial_id(*t)}: {status}", flush=True)
    print("Done. Next: `python3 -m harness.bench collect && python3 -m harness.bench report`")


def cmd_collect(args, exp):
    root = results_root(exp)
    idx = telemetry.load_otel(ROOT / "results/otel")
    egress = telemetry.load_egress(ROOT / "results/egress/egress.jsonl")
    n = 0
    for tdir in sorted((root / "trials").glob("*")):
        if (tdir / "trial.json").is_file():
            write_json(tdir / "metrics.json", telemetry.collect_trial(tdir, idx, egress))
            n += 1
    print(f"metrics.json written for {n} trials ({len(idx)} trials have OTEL data)")


def cmd_smoke(args, exp):
    args.task = args.task or "feature-range-span"
    exp = dict(exp)
    exp["name"] = exp["name"] + "-smoke"   # never mix smoke trials into the study's results
    exp["limits"] = {**exp["limits"], "wall_clock_minutes": 15, "max_budget_usd": 3}
    compose_up()
    tdir = results_root(exp) / "trials" / trial_id(args.harness, args.condition, args.task, 0)
    try:
        g = run_trial(exp, args.harness, args.condition, args.task, 0, force=True)
    except RuntimeError as e:
        raise SystemExit(f"SMOKE FAILED before the agent could work: {e}")
    time.sleep(8)  # let the collector flush
    m = telemetry.collect_trial(tdir, telemetry.load_otel(ROOT / "results/otel"),
                                telemetry.load_egress(ROOT / "results/egress/egress.jsonl"))
    write_json(tdir / "metrics.json", m)
    print(json.dumps({"resolved": g["resolved"], "checks": g["checks"], "headline": m["headline"],
                      "otel": {k: m["otel"][k] for k in ("spans", "log_records", "operations")},
                      "transcript_source": m["transcript"].get("source"),
                      "subagents": m["transcript"].get("subagents") or m["otel"].get("subagents"),
                      "hooks": {k: m["hooks"].get(k) for k in ("events", "by_event", "subagents", "snapshots", "compactions", "snapshot_overhead_s")},
                      "tests": {k: m["tests"].get(k) for k in ("runs", "build_errors", "runs_with_failures", "first_all_green_s", "trajectory")},
                      "egress": m.get("egress")}, indent=2, default=str))
    problems = []
    if not m["headline"]["tool_calls"]:
        problems.append("no tool calls parsed: check transcript parser field names")
    if not (m["headline"]["input_tokens"] or m["headline"]["premium_requests"]):
        problems.append("no token usage parsed: check transcript/OTEL mapping")
    if not m["otel"]["spans"] and not m["otel"]["log_records"]:
        problems.append("no OTEL data for this trial: is the collector up and reachable on network 'bench'?")
    if exp["conditions"][args.condition]["architecture"] == "multi" and not m["headline"]["subagent_invocations"]:
        problems.append("MANIPULATION CHECK FAILED: multi-agent condition but no sub-agent invocations detected")
    if args.harness == "claude":
        if not m["hooks"].get("events"):
            problems.append("no hook events: hooks.json not loaded (check `--settings` and out/hooks.jsonl)")
        elif not m["hooks"].get("snapshots"):
            problems.append("hooks fired but no workspace snapshot was written (check out/hooks.jsonl snapshot_error)")
        if exp["conditions"][args.condition]["architecture"] == "multi" and not m["hooks"].get("subagents"):
            problems.append("no SubagentStart/Stop hook pairs: per-sub-agent timing unavailable")
    if not m["tests"].get("runs"):
        problems.append("no per-run test results: the agent ran no tests, or the mvn shim could not read surefire reports")
    eg = m.get("egress") or {}
    if not eg.get("connections"):
        problems.append("no egress records for this trial: is HTTPS_PROXY used and egress-proxy up? (results/egress/egress.jsonl)")
    elif eg.get("denied"):
        problems.append(f"egress denied (agent or CLI tried to reach non-allowed hosts): {eg.get('denied_hosts')}")
    # Condition files the CLI silently failed to load would invalidate the condition.
    logs = ""
    for f in list((tdir / "out").glob("copilot-logs/*.log")) + [tdir / "out/agent.stderr"]:
        if f.is_file():
            logs += f.read_text(errors="replace")
    for line in logs.splitlines():
        if any(k in line for k in ("Skill load error", "Agent load error", "failed to parse YAML", "Invalid agent")):
            problems.append("CONDITION FILE NOT LOADED: " + line.split("] ")[-1][:200])
    print("\n".join(["SMOKE OK"] if not problems else ["SMOKE PROBLEMS:"] + [" - " + p for p in problems]))
    print(f"Inspect: {tdir}")


def cmd_report(args, exp):
    subprocess.run([sys.executable, str(ROOT / "analysis/analyze.py"), str(results_root(exp))], check=True)


def main():
    ap = argparse.ArgumentParser(prog="bench")
    ap.add_argument("--config", help="experiment yaml (default config/experiment.yaml)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build")
    v = sub.add_parser("validate"); v.add_argument("--task")
    s = sub.add_parser("smoke"); s.add_argument("--harness", required=True); s.add_argument("--condition", default="S0"); s.add_argument("--task")
    r = sub.add_parser("run")
    for flag in ("--harness", "--condition", "--task"):
        r.add_argument(flag)
    r.add_argument("--reps", type=int)
    r.add_argument("--parallel", type=int, default=2)
    r.add_argument("--dry-run", action="store_true")
    r.add_argument("--force", action="store_true", help="re-run trials that already have results")
    r.add_argument("--keep-workspaces", action="store_true")
    sub.add_parser("collect")
    sub.add_parser("report")
    args = ap.parse_args()
    exp = load_experiment(args.config)
    {"build": cmd_build, "validate": cmd_validate, "smoke": cmd_smoke, "run": cmd_run,
     "collect": cmd_collect, "report": cmd_report}[args.cmd](args, exp)


if __name__ == "__main__":
    main()
