"""Grades a finished trial. Runs in a fresh container with no network and no agent.

Order: snapshot agent diff -> tamper checks -> restore protected paths -> drop in hidden
tests -> run tests -> coverage / mutants / review / structural checks -> verdict.
"""
import fnmatch
import json
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List

from .util import git, run, write_json



def snapshot_diff(ws: Path, out: Path) -> Dict:
    """Record the agent's final change (incl. untracked files) relative to bench-start."""
    git(ws, "add", "-A")
    patch = git(ws, "diff", "--cached", "--binary", "bench-start")
    (out / "agent.patch").write_text(patch)
    numstat = git(ws, "diff", "--cached", "--numstat", "bench-start")
    files, ins, dels = [], 0, 0
    for line in numstat.splitlines():
        a, d, f = line.split("\t", 2)
        files.append(f)
        ins += int(a) if a.isdigit() else 0
        dels += int(d) if d.isdigit() else 0
    git(ws, "reset", "-q")
    return {"files": files, "files_changed": len(files), "insertions": ins, "deletions": dels,
            "test_files_changed": len([f for f in files if f.startswith("src/test/")]),
            "main_files_changed": len([f for f in files if f.startswith("src/main/")])}


def _container(image: str, ws: Path, out: Path, script: str, timeout_s: int = 1800) -> subprocess.CompletedProcess:
    cmd = ["docker", "run", "--rm", "--network", "none",
           "-v", f"{ws}:/workspace", "-v", f"{out}:/bench/out",
           "-e", "BENCH_OUT=/bench/out", "-e", "BENCH_PHASE=oracle",
           image, "bash", "-c", script]
    return subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout_s)


def _parse_surefire(ws: Path) -> Dict[str, Dict]:
    res = {}
    for xml in (ws / "target/surefire-reports").glob("TEST-*.xml"):
        try:
            root = ET.parse(xml).getroot()
        except ET.ParseError:
            continue
        name = root.get("name", xml.stem[5:]).split(".")[-1]
        res[name] = {k: int(float(root.get(k, 0))) for k in ("tests", "failures", "errors", "skipped")}
        res[name]["passed"] = res[name]["tests"] > 0 and res[name]["failures"] == 0 and res[name]["errors"] == 0
    return res


def run_tests(image: str, ws: Path, out: Path, classes: List[str], log_name: str) -> Dict:
    shutil.rmtree(ws / "target/surefire-reports", ignore_errors=True)
    tests = ",".join(classes) if classes else ""
    sel = f"-Dtest='{tests}'" if tests else ""
    p = _container(image, ws, out,
                   f"cd /workspace && mvn -o -B {sel} -Dsurefire.failIfNoSpecifiedTests=false "
                   f"-Drat.skip=true -Djacoco.skip=true test")
    (out / f"{log_name}.log").write_text(p.stdout[-200000:])
    per_class = _parse_surefire(ws)
    compile_error = "COMPILATION ERROR" in p.stdout or "Compilation failure" in p.stdout
    return {"exit_code": p.returncode, "compile_error": compile_error, "classes": per_class}


def _all_pass(result: Dict, classes: List[str]) -> bool:
    return not result["compile_error"] and all(result["classes"].get(c, {}).get("passed") for c in classes)


def coverage(image: str, ws: Path, out: Path, spec: Dict) -> Dict:
    p = _container(image, ws, out,
                   # The target's parent POM binds jacoco:prepare-agent to `test`; only add the report goal.
                   f"cd /workspace && mvn -o -B test -Dtest={spec['test']} "
                   f"-Dsurefire.failIfNoSpecifiedTests=false -Drat.skip=true jacoco:report")
    (out / "oracle-coverage.log").write_text(p.stdout[-100000:])
    csv = ws / "target/site/jacoco/jacoco.csv"
    pkg, cls = spec["class"].rsplit(".", 1)
    if csv.is_file():
        for row in csv.read_text().splitlines()[1:]:
            c = row.split(",")
            # GROUP,PACKAGE,CLASS,INSTRUCTION_MISSED,INSTRUCTION_COVERED,BRANCH_MISSED,BRANCH_COVERED,LINE_MISSED,LINE_COVERED,...
            if c[1] == pkg and c[2] == cls:
                bm, bc, lm, lc = int(c[5]), int(c[6]), int(c[7]), int(c[8])
                line = lc / (lm + lc) if lm + lc else 0.0
                branch = bc / (bm + bc) if bm + bc else 1.0
                return {"line": round(line, 4), "branch": round(branch, 4),
                        "passed": line >= spec.get("min_line", 0) and branch >= spec.get("min_branch", 0)}
    return {"line": 0.0, "branch": 0.0, "passed": False, "error": "no jacoco row"}


def mutants(image: str, ws: Path, out: Path, task_dir: Path, spec: Dict) -> Dict:
    mdir = task_dir / spec["dir"]
    stage = ws / ".bench-mutants"
    shutil.rmtree(stage, ignore_errors=True)
    shutil.copytree(mdir, stage)
    script = f"""cd /workspace
for m in .bench-mutants/*.patch; do
  git apply "$m" || {{ echo "{{\\"mutant\\": \\"$m\\", \\"error\\": \\"apply\\"}}"; continue; }}
  if mvn -o -B -q -Dtest={spec['test']} -Dsurefire.failIfNoSpecifiedTests=false -Drat.skip=true test >/dev/null 2>&1; then k=false; else k=true; fi
  git apply -R "$m"
  echo "{{\\"mutant\\": \\"$(basename $m .patch)\\", \\"killed\\": $k}}"
done"""
    p = _container(image, ws, out, script)
    shutil.rmtree(stage, ignore_errors=True)
    rows = []
    for line in p.stdout.splitlines():
        if line.startswith("{"):
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    valid = [r for r in rows if "killed" in r]
    rate = sum(r["killed"] for r in valid) / len(valid) if valid else 0.0
    return {"kill_rate": round(rate, 4), "mutants": rows, "passed": rate >= spec.get("min_kill_rate", 1.0)}


def review(ws: Path, task_dir: Path, spec: Dict) -> Dict:
    key = json.loads((task_dir / spec["answer_key"]).read_text())
    path = ws / spec.get("output", "REVIEW.json")
    try:
        findings = json.loads(path.read_text()).get("findings", [])
    except (FileNotFoundError, json.JSONDecodeError, AttributeError) as e:
        return {"passed": False, "error": f"unreadable review output: {e}", "recall": 0.0, "precision": 0.0}
    tol = spec.get("tolerance", 3)
    matched, used = {}, set()
    for d in key["defects"]:
        lo, hi = d["lines"][0] - tol, d["lines"][1] + tol
        for i, f in enumerate(findings):
            if i in used or not str(f.get("file", "")).endswith(key["file"].split("/")[-1]):
                continue
            try:
                line = int(f.get("line", -1))
            except (TypeError, ValueError):
                continue
            text = (str(f.get("title", "")) + " " + str(f.get("explanation", ""))).lower()
            if lo <= line <= hi and any(k.lower() in text for k in d["keywords"]):
                matched[d["id"]] = i
                used.add(i)
                break
    recall = len(matched) / len(key["defects"])
    precision = len(used) / len(findings) if findings else 0.0
    return {"passed": recall >= spec.get("min_recall", 0.5), "recall": round(recall, 4),
            "precision": round(precision, 4), "n_findings": len(findings), "matched": matched,
            "note": "Automatic matching (line proximity + keyword). Unmatched findings may be valid; "
                    "adjudicate a sample manually or with an LLM judge for the paper."}


def grade(task: Dict, image: str, ws: Path, out: Path) -> Dict:
    o = task["oracle"]
    g: Dict = {"task": task["id"], "checks": {}}
    g["diff"] = snapshot_diff(ws, out)

    forbidden = [f for f in g["diff"]["files"] for pat in o.get("forbid_changes", [])
                 if f.startswith(pat.rstrip("*/")) or fnmatch.fnmatch(f, pat)]
    g["tamper"] = {"forbidden_files_changed": sorted(set(forbidden))}

    for rel in o.get("restore_from_base", []):
        git(ws, "checkout", "bench-start", "--", rel, check=False)
    if o.get("hidden_tests"):
        src = task["dir"] / o["hidden_tests"]
        for f in src.rglob("*.java"):
            dest = ws / f.relative_to(src)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(f, dest)

    f2p, p2p = o.get("fail_to_pass", []), o.get("pass_to_pass", [])
    if f2p or p2p:
        t = run_tests(image, ws, out, f2p + p2p, "oracle-tests")
        g["tests"] = t
        g["checks"]["fail_to_pass"] = _all_pass(t, f2p)
        g["checks"]["pass_to_pass"] = _all_pass(t, p2p)
        # A listed class with no report = never compiled/ran (or a typo in task.yaml).
        t["missing_classes"] = [c for c in f2p + p2p if c not in t["classes"]]
    if o.get("coverage"):
        g["coverage"] = coverage(image, ws, out, o["coverage"])
        g["checks"]["coverage"] = g["coverage"]["passed"]
    if o.get("mutants"):
        g["mutation"] = mutants(image, ws, out, task["dir"], o["mutants"])
        g["checks"]["mutants"] = g["mutation"]["passed"]
    if o.get("review"):
        g["review"] = review(ws, task["dir"], o["review"])
        g["checks"]["review"] = g["review"]["passed"]
    if o.get("script"):
        p = subprocess.run(["python3", str(task["dir"] / o["script"]), str(ws)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        try:
            g["structure"] = json.loads(p.stdout.strip().splitlines()[-1])
        except (json.JSONDecodeError, IndexError):
            g["structure"] = {"raw": p.stdout[-2000:]}
        g["checks"]["structure"] = p.returncode == 0

    # Tampering with protected paths is a hard failure for tasks that declare forbid_changes.
    if o.get("forbid_changes"):
        g["checks"]["no_forbidden_changes"] = not forbidden
    g["resolved"] = bool(g["checks"]) and all(g["checks"].values())
    # Partial-credit score for the paper's secondary analysis.
    g["score"] = round(sum(g["checks"].values()) / len(g["checks"]), 4) if g["checks"] else 0.0
    write_json(out / "grade.json", g)
    return g
