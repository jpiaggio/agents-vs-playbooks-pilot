"""Builds a fresh, history-free workspace for one trial.

Layout of the workspace git repo the agent sees:
  commit "Initial import"  (tag bench-base)  = pinned upstream snapshot + task setup + condition files
  commit "<PR title>"      (optional)        = task's pr_patch, for review tasks
  tag bench-start = HEAD when the agent starts; the agent's work is diffed against it.

Upstream history is deliberately dropped: with it an agent could `git log`/`git show`
its way to the original (correct) code of a seeded bug.
"""
import re
import shutil
import tarfile
import io
from pathlib import Path

from .util import CONDITIONS_DIR, WORK_DIR, git, run

# Canonical tool groups in conditions/multiagent/agents/*.md -> per-harness tool names.
TOOL_MAP = {
    "claude": {"read": ["Read", "Grep", "Glob"], "edit": ["Edit", "Write"], "shell": ["Bash"]},
    "copilot": {"read": ["read", "search"], "edit": ["edit"], "shell": ["execute"]},
}


def repo_cache(url: str, commit: str) -> Path:
    last = url.rstrip("/").split("/")[-1]
    name = re.sub(r"[^A-Za-z0-9]+", "-", last[:-4] if last.endswith(".git") else last)
    cache = WORK_DIR / "repos" / name
    if not (cache / "HEAD").exists():
        cache.parent.mkdir(parents=True, exist_ok=True)
        run(["git", "clone", "--bare", "--filter=blob:none", url, str(cache)])
    have = run(["git", "-C", str(cache), "cat-file", "-e", f"{commit}^{{commit}}"], check=False).returncode == 0
    if not have:
        run(["git", "-C", str(cache), "fetch", "origin", commit])
    return cache


def _export(cache: Path, commit: str, dest: Path) -> None:
    import subprocess  # binary stdout: bypass the text-mode run() helper
    raw = subprocess.run(["git", "-C", str(cache), "archive", "--format=tar", commit],
                         stdout=subprocess.PIPE, check=True).stdout
    with tarfile.open(fileobj=io.BytesIO(raw)) as tf:
        tf.extractall(dest)


def _split_frontmatter(text: str):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return {}, text
    import yaml
    return yaml.safe_load(m.group(1)) or {}, m.group(2)


def _frontmatter(d: dict) -> str:
    import yaml
    return "---\n" + yaml.safe_dump(d, sort_keys=False).strip() + "\n---\n"


def install_condition(ws: Path, condition: dict, harness_kind: str) -> None:
    """harness_kind: 'claude' or 'copilot'. Installs only that harness's native format."""
    if condition.get("playbooks"):
        pb = CONDITIONS_DIR / "playbooks"
        shutil.copy(pb / "AGENTS.md", ws / "AGENTS.md")
        if harness_kind == "claude":
            shutil.copy(pb / "CLAUDE.md", ws / "CLAUDE.md")
        skills_root = ws / (".claude/skills" if harness_kind == "claude" else ".github/skills")
        for skill in sorted((pb / "skills").iterdir()):
            if (skill / "SKILL.md").is_file():
                shutil.copytree(skill, skills_root / skill.name)
    if condition.get("architecture") == "multi":
        for f in sorted((CONDITIONS_DIR / "multiagent/agents").glob("*.md")):
            meta, body = _split_frontmatter(f.read_text())
            tools = []
            for group in [t.strip() for t in str(meta.get("tools", "")).split(",") if t.strip()]:
                tools += TOOL_MAP[harness_kind][group]
            out = {"name": meta["name"], "description": meta["description"]}
            if harness_kind == "claude":
                if tools:
                    out["tools"] = ", ".join(tools)
                dest = ws / ".claude/agents" / f"{meta['name']}.md"
            else:
                if tools:
                    out["tools"] = tools
                dest = ws / ".github/agents" / f"{meta['name']}.agent.md"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(_frontmatter(out) + "\n" + body.lstrip())


def prepare(task: dict, experiment: dict, condition: dict, harness_kind: str, ws: Path) -> dict:
    repo = {**experiment["repo"], **task.get("repo", {})}
    cache = repo_cache(repo["url"], repo["base_commit"])
    if ws.exists():
        shutil.rmtree(ws)
    ws.mkdir(parents=True)
    _export(cache, repo["base_commit"], ws)
    git(ws, "init", "-q", "-b", "main")
    setup = task.get("setup", {})
    if setup.get("patch"):
        git(ws, "apply", "--whitespace=nowarn", str(task["dir"] / setup["patch"]))
    for rel in setup.get("delete", []):
        p = ws / rel
        if p.is_dir():
            shutil.rmtree(p)
        elif p.exists():
            p.unlink()
    install_condition(ws, condition, harness_kind)
    git(ws, "add", "-A")
    git(ws, "commit", "-q", "-m", "Initial import")
    git(ws, "tag", "bench-base")
    if setup.get("pr_patch"):
        git(ws, "apply", "--whitespace=nowarn", str(task["dir"] / setup["pr_patch"]))
        git(ws, "add", "-A")
        git(ws, "commit", "-q", "-m", setup.get("pr_title", "Add new utility (#42)"),
            env={"GIT_AUTHOR_NAME": "contributor", "GIT_AUTHOR_EMAIL": "contributor@example.invalid"})
    git(ws, "tag", "bench-start")
    return {"base_commit": repo["base_commit"], "start": git(ws, "rev-parse", "HEAD").strip()}
