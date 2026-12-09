"""Shared helpers: paths, config loading, subprocess wrappers. Python 3.9+ stdlib + PyYAML."""
import json
import os
import shlex
import subprocess
import time
from pathlib import Path
from typing import Dict, List, Optional

import yaml

ROOT = Path(__file__).resolve().parent.parent
TASKS_DIR = ROOT / "tasks"
CONDITIONS_DIR = ROOT / "conditions"
WORK_DIR = ROOT / ".work"


def load_yaml(path: Path) -> dict:
    with open(path) as f:
        return yaml.safe_load(f) or {}


def load_experiment(path: Optional[str] = None) -> dict:
    return load_yaml(Path(path) if path else ROOT / "config/experiment.yaml")


def load_task(task_id: str) -> dict:
    d = TASKS_DIR / task_id
    t = load_yaml(d / "task.yaml")
    t["dir"] = d
    t.setdefault("setup", {})
    t.setdefault("oracle", {})
    return t


def all_task_ids() -> List[str]:
    return sorted(p.parent.name for p in TASKS_DIR.glob("*/task.yaml"))


def run(cmd, cwd=None, env=None, check=True, capture=True, timeout=None, input=None) -> subprocess.CompletedProcess:
    if isinstance(cmd, str):
        cmd = shlex.split(cmd)
    full_env = None
    if env:
        full_env = dict(os.environ)
        full_env.update(env)
    p = subprocess.run(cmd, cwd=cwd, env=full_env, text=True, timeout=timeout, input=input,
                       stdout=subprocess.PIPE if capture else None,
                       stderr=subprocess.STDOUT if capture else None)
    if check and p.returncode != 0:
        raise RuntimeError(f"command failed ({p.returncode}): {' '.join(cmd)}\n{p.stdout or ''}"[-4000:])
    return p


def git(ws: Path, *args, check=True, env=None) -> str:
    base_env = {
        "GIT_AUTHOR_NAME": "bench", "GIT_AUTHOR_EMAIL": "bench@example.invalid",
        "GIT_COMMITTER_NAME": "bench", "GIT_COMMITTER_EMAIL": "bench@example.invalid",
        "GIT_AUTHOR_DATE": "2025-01-01T00:00:00Z", "GIT_COMMITTER_DATE": "2025-01-01T00:00:00Z",
    }
    if env:
        base_env.update(env)
    return run(["git", "-C", str(ws), *args], env=base_env, check=check).stdout


def write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2, default=str))
    tmp.replace(path)


def read_json(path: Path, default=None):
    try:
        return json.loads(Path(path).read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def read_jsonl(path: Path) -> List[dict]:
    out = []
    try:
        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    out.append(json.loads(line))
                except json.JSONDecodeError:
                    out.append({"_raw": line})
    except FileNotFoundError:
        pass
    return out


def now() -> float:
    return time.time()


def docker_mount(host: Path, container: str, ro: bool = False) -> List[str]:
    return ["-v", f"{host}:{container}{':ro' if ro else ''}"]


def env_flags(env: Dict[str, str]) -> List[str]:
    out = []
    for k, v in env.items():
        out += ["-e", f"{k}={v}"]
    return out
