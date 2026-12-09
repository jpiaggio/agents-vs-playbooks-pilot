# Agents vs. Playbooks: a controlled pilot on a production coding agent

Code, data and paper for **"Sub-Agents Cost More, Playbooks Change Behaviour: A Controlled
Pilot on a Production Coding Agent"** (Juan Piaggio, 2026).

📄 **[Read the paper (PDF)](paper/main.pdf)** · [LinkedIn summary slides](paper/linkedin/carousel.pdf)

![Sub-agent compute overhead by task](paper/figures/fig_overhead.png)

We compare two ways of structuring an AI coding agent on a real Java codebase (Apache
Commons Lang 3.18.0), in a 2×2 factorial design on GitHub Copilot CLI with the model,
tools, prompt and limits held fixed:

| Condition | Architecture | Guidance |
|---|---|---|
| S0 | single agent | none (control) |
| S1 | single agent | `AGENTS.md` + 5 playbooks (skills) |
| M0 | orchestrator + 4 sub-agents | none |
| M1 | orchestrator + 4 sub-agents | `AGENTS.md` + 5 playbooks |

## Results in brief

64 trials: 4 tasks (bug fix, feature, refactoring, test generation) × 4 conditions × 4 repetitions.

- **Success:** all 64 trials were resolved by the hidden oracles, so neither sub-agents
  nor playbooks improved success on these tasks.
- **Cost:** sub-agents used **2.55×** the Copilot AI units of a single agent
  (95% CI 1.61–3.59) and took **2.18×** as long. The overhead grew with task size, from
  1.3× on a one-line bug fix to 3.8× on a feature.
- **Process:** playbooks added little cost (1.20× AI units) but made single agents run
  the tests **1.94×** as often.

| Condition | AI units | Input tokens | Output tokens | Wall (s) | Tool calls | Test runs |
|---|---|---|---|---|---|---|
| S0 | 11.2 | 211k | 4.4k | 71 | 9.0 | 1.7 |
| S1 | 12.9 | 272k | 5.0k | 88 | 10.8 | 2.9 |
| M0 | 33.5 | 401k | 15.8k | 162 | 33.4 | 3.1 |
| M1 | 32.7 | 470k | 15.6k | 178 | 30.1 | 3.7 |

Setup: Copilot CLI 1.0.121, model `claude-sonnet-5.5`, reasoning effort high, 20-minute
and 200-turn limits, all trials run on 9 December 2026.

## Repository layout

```
paper/                 main.pdf, LaTeX source, figures/, linkedin/ (summary slides)
data/
  report/              trials.csv (one row per trial), summary tables, effects, figures
  trials/<trial_id>/   per-trial data (see below)
  otel/                OpenTelemetry traces, metrics and logs from the collector
  egress/              every outbound connection attempt, per trial
analysis/              analyze.py (tables, contrasts, figures), cost_ratios.py (paper Table 3)
conditions/            the exact files installed for each condition (playbooks, agent definitions)
tasks/                 task prompts, setup patches and hidden oracles
harness/               benchmark harness (workspace prep, agent adapters, oracle, telemetry)
docker/                trial image and OpenTelemetry collector config
docs/                  METHODOLOGY.md (study protocol), HARNESS.md (how to run the harness)
```

Each trial directory contains `trial.json` (condition, task, model), `grade.json`
(oracle result), `metrics.json` (normalised telemetry) and `out/` with the agent's
event stream (`transcript.jsonl`), the session summary, the final diff (`agent.patch`),
every `mvn`/`git`/`java` call (`commands.jsonl`) and per-run test results.

## Reproducing the tables

```bash
pip install -r requirements.txt numpy
python3 analysis/analyze.py data          # rewrites data/report/
python3 analysis/cost_ratios.py data/report/trials.csv
python3 analysis/fig_overhead.py data/report/trials.csv paper/figures/fig_overhead.pdf paper/figures/fig_overhead.png
```

To run new trials, see [docs/HARNESS.md](docs/HARNESS.md).

## Notes on the data

- Copilot CLI's internal debug logs are not included. The account's pseudonymous id in the
  OpenTelemetry traces (`enduser.pseudo.id`) is replaced with `redacted`.
- The study protocol in `docs/METHODOLOGY.md` was written for Claude Code; the campaign ran
  on Copilot CLI for cost reasons, with conditions, tasks, oracles and limits unchanged.
  The paper reports this deviation. The Claude Code adapter remains in `harness/`.
- Only 4 of the 8 tasks in `tasks/` were run in this pilot.

## Licence

Code: MIT ([LICENSE](LICENSE)). Data and paper: CC BY 4.0 ([LICENSE-DATA](LICENSE-DATA)).
Task patches and agent diffs modify Apache Commons Lang, which is under the Apache License 2.0.
