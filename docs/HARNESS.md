# Agents vs. Playbooks: a telemetry-rich benchmark for AI coding agents

A reproducible harness that compares **multi-agent orchestration** with a **single agent
guided by playbooks** on a real Java codebase. It runs on **Claude Code** and records detailed telemetry for every trial.
(A GitHub Copilot CLI adapter is included but disabled in `config/experiment.yaml`.)

- Target: Apache Commons Lang 3.18.0 (about 100k lines, Maven, JUnit 5), as a history-free snapshot
- Scenarios: bug fix, feature, refactoring, test generation, code review (8 pilot tasks)
- Design: 2×2 factorial (single/multi × no-playbooks/playbooks) × k repetitions, on Claude Code
- Oracles: hidden tests, protected-test restore, JaCoCo coverage, hidden mutants, structural checks, review answer key
- Telemetry: CLI event stream + OpenTelemetry + lifecycle hooks (per-tool and per-sub-agent timing, compactions) + a workspace snapshot after every edit + per-run test results + an egress log + command shims + container stats

The study protocol (research questions, threats to validity, analysis plan) is in [METHODOLOGY.md](METHODOLOGY.md).

## Layout

```
config/experiment.yaml     matrix: harnesses, models, conditions, repetitions, limits
conditions/playbooks/      AGENTS.md + skills (bugfix, feature, refactor, test-writing, code-review)
conditions/multiagent/     orchestrator, explorer, implementer, tester, reviewer
tasks/<id>/                task.yaml, prompt.md, setup/reference patches, hidden oracle files
harness/                   bench CLI: workspace prep, agent adapters, oracle, telemetry normaliser
docker/                    trial image (JDK17, Maven, both CLIs, shims) + OTEL collector config
analysis/analyze.py        tables, bootstrap contrasts, regression, figures
```

## Quick start

```bash
python3 -m venv .venv && source .venv/bin/activate   # once per terminal: `source .venv/bin/activate`
pip install -r requirements.txt
python3 -m harness.bench build                # trial image; prints CLI versions to record
docker compose up -d   # or docker-compose     # OTEL collector + egress proxy (also started by run/smoke)

python3 -m harness.bench validate             # oracles: base must fail, reference must pass (no agents, no cost)

export ANTHROPIC_API_KEY=...                  # Claude Code

# One cheap trial. Check telemetry parsing and that the multi-agent condition really delegates:
python3 -m harness.bench smoke --harness claude  --condition M1

python3 -m harness.bench run --dry-run        # 4 conditions × 8 tasks × 5 reps = 160 trials
python3 -m harness.bench run --parallel 3     # resumable; finished trials are skipped
python3 -m harness.bench collect              # normalise telemetry -> metrics.json per trial
python3 -m harness.bench report               # results/<exp>/report/{trials.csv, summary_*.csv, effects.txt, fig_*.png}
```

Filter with `--harness`, `--condition`, `--task` and `--reps` to run a pilot slice first,
for example `run --task bugfix-range-overlap --reps 2`.

## How a trial works

1. **Workspace.** The pinned snapshot is exported without history. The task setup is applied
   (seeded bug, deleted tests, or a PR commit). Condition files are installed in the
   harness's native format, then committed and tagged `bench-start`.
2. **Agent.** A fresh container runs on network `bench`. The same prompt, model, effort
   and wall-clock limit apply to every cell. Web tools, curl/wget and MCP servers are disabled.
   The CLI's JSON event stream is timestamped into `transcript.jsonl`. OTEL goes to the
   collector, tagged `bench.trial_id`. PATH shims log every `mvn`/`git`/`java` call, and `docker stats` is sampled every 5 seconds.
3. **Oracle.** A fresh container runs with `--network none`. It snapshots `agent.patch`,
   checks for forbidden edits, restores protected tests, copies hidden tests in, then runs
   the tests and any coverage, mutant, review or structural checks. The result goes to `grade.json`.
4. **Collect.** The transcript, OTEL, shim and resource data are merged into `metrics.json`
   with a harness-comparable `headline` block.

## Adding tasks

Create `tasks/<id>/task.yaml`:

```yaml
id: my-task
scenario: bugfix | feature | refactor | testgen | review
difficulty: easy | medium | hard
setup:                     # all optional
  patch: setup.patch       # folded into the initial commit (invisible to the agent)
  delete: [path, ...]
  pr_patch: pr.patch       # separate commit on top (review tasks)
prompt: prompt.md
reference: reference.patch # for `validate`; seeded bugs use reverse(setup.patch)
repo: {url: ..., base_commit: ...}   # optional per-task override (other repositories)
oracle:
  restore_from_base: [src/test]
  hidden_tests: hidden     # tree copied over the workspace before grading
  fail_to_pass: [TestClass, ...]
  pass_to_pass: [TestClass, ...]
  coverage: {class: fqcn, test: TestClass, min_line: 0.9, min_branch: 0.85}
  mutants: {dir: hidden/mutants, test: TestClass, min_kill_rate: 0.85}
  review: {answer_key: hidden/defects.json, output: REVIEW.json, tolerance: 3, min_recall: 0.67}
  script: hidden/check.py  # exit 0 = pass, prints JSON
  forbid_changes: [src/main]
```

Then run `python3 -m harness.bench validate --task my-task`.

## Before the real campaign

- Run `smoke` on both harnesses after any CLI upgrade. Event schemas change between
  versions, and the parsers in `harness/telemetry.py` are deliberately tolerant but must be checked.
- Confirm the multi-agent conditions actually delegate (the smoke test checks this) and that
  Copilot loads `.github/agents` and `.github/skills` (`copilot instruction`/`skill` subcommands).
- Pin `CLAUDE_CODE_VERSION` and `COPILOT_CLI_VERSION` in `docker/Dockerfile`.
- Grow the task set to ≥ 20–30 tasks (see the methodology) and pre-register the analysis.
