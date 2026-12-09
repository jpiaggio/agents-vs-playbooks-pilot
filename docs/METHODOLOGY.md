# Methodology: Multi-agent orchestration vs. single agent with playbooks

This document is the study protocol. Freeze it (git tag) **before** the main run and report
any deviation in the paper.

## 1. Research questions

- **RQ1 (architecture).** Does decomposing work across an orchestrator and specialised
  sub-agents improve task success compared with a single agent?
- **RQ2 (guidance).** Does repository guidance (an `AGENTS.md` plus on-demand playbooks/skills)
  improve task success for a single agent? For a multi-agent team?
- **RQ3 (interaction).** Are the two substitutes or complements? Does "single agent + playbooks" match "multi-agent"?
- **RQ4 (cost/process).** What do the gains cost in tokens, money, wall-clock time and tool
  calls, and how does process differ (exploration, test runs, time to first green test)?
- *(Out of scope: whether the findings hold across harnesses. The study uses Claude Code only;
  a GitHub Copilot CLI adapter is included, disabled, for future replication.)*

## 2. Design

Full factorial **2 (architecture: single | multi) × 2 (guidance: none | playbooks)** within
subjects (tasks), run on **Claude Code** with a single pinned model, with **k ≥ 5 repetitions** per cell:

| Condition | Architecture | Playbooks | Files installed in the workspace |
|---|---|---|---|
| S0 | single | no  | nothing (control) |
| S1 | single | yes | `AGENTS.md` (+`CLAUDE.md` → `@AGENTS.md`), 5 skills |
| M0 | multi  | no  | 5 agent definitions; session starts as `orchestrator` |
| M1 | multi  | yes | both |

Conditions are defined once (`conditions/`) and installed in Claude Code's **native**
format (`.claude/agents`, `.claude/skills`, `CLAUDE.md`).

**Model control.** Every cell uses the same model id (`claude-sonnet-5-5`) and reasoning
effort, so the only manipulated factors are architecture and guidance.

## 3. Tasks

The target is **Apache Commons Lang 3.18.0** (commit `5b59487`), about 100k lines of main
Java code with roughly 260 test classes. It is public, permissively licensed, and has a
fast, deterministic Maven/JUnit 5 build. Agents see a **history-free snapshot**, so they
cannot `git log` their way to an answer.

| Task | Scenario | Construction | Oracle |
|---|---|---|---|
| bugfix-range-overlap | bug fix | seeded logic bug, issue-style report | existing tests (restored) |
| bugfix-abbreviate-middle | bug fix | seeded off-by-one | existing tests (restored) |
| bugfix-charsequence-region | bug fix (root cause in a package-private helper) | seeded bounds bug, **not** caught by existing tests | hidden regression test + related suites |
| feature-range-span | feature | spec in the prompt | hidden behavioural tests |
| feature-array-chunk | feature (generics + primitive overloads) | spec in the prompt | hidden behavioural tests |
| refactor-abbreviator | refactoring | extract class from a 9k-line file | structural check + regression suites, tests must be unchanged |
| testgen-charsetutils | test generation | existing test class deleted | JaCoCo line ≥ 95% and branch ≥ 90%, plus a **hidden mutant set** (kill rate ≥ 85%) |
| review-stats-pr | code review | green PR with 6 planted defects | precision/recall against an answer key |

**Oracle validity** (`bench validate`): every oracle must (a) reject the untouched base and
(b) accept a reference solution. Report this table in the paper.

**Extending the suite.** Add a directory under `tasks/` (see the existing ones). A paper needs
**≥ 20–30 tasks** for task-level inference; 8 tasks is a pilot. Good sources:
1. More seeded bugs (mutation-style, at varying distance from the symptom).
2. Real historical fixes: pick merged Commons Lang PRs with tests, check out the parent
   commit, use the PR's new tests as `fail_to_pass` (SWE-bench style). Bump `base_commit` per task.
3. Instances from Multi-SWE-bench / SWE-bench-java for comparability with prior work
   (use `repo:` override per task).
4. Hold out a few tasks as a **pilot set** used only to debug playbooks and agent prompts,
   never in the evaluation set.

## 4. Controls and threats to validity

| Threat | Mitigation in this harness |
|---|---|
| Playbooks tailored to tasks | Write playbooks from repository knowledge only, ideally by someone blind to the tasks; freeze them before the run; publish them. |
| Contamination (agent fetches upstream code) | No web tools, no `curl`/`wget`, no MCP servers, no upstream git history, the target's own jar removed from the Maven cache. Transcripts are scanned for markers (`contamination_flags`). Trial containers run on an internal Docker network whose only route out is a logging egress proxy that tunnels to `*.anthropic.com` and refuses everything else; every attempt, allowed or refused, is logged per trial (`results/egress/egress.jsonl`) and reported (`egress_denied`). Maven runs offline. |
| Oracle tampering (editing tests) | Protected paths are restored from `bench-start` before grading; hidden tests are copied in after the agent exits; `forbid_changes` changes are recorded and fail the trial. |
| Non-determinism | k ≥ 5 repetitions; report variance; randomised, interleaved trial order (seeded) to spread API drift and time of day over all cells. |
| Version drift | Pin CLI versions in the Docker build args; record `claude --version` and the model id; run the campaign in a short window. |
| Unequal budgets | Same caps for every cell (20 min wall clock, US$3 via `--max-budget-usd`, reasoning effort `medium`); a trial that hits a cap counts as unresolved; report cost and tokens as outcomes. Agents run Maven in quiet mode (`MAVEN_ARGS=-q`, stated in the prompt) to cut log tokens; failures are still printed. |
| Single harness (external validity) | Results are claims about Claude Code with one model. State this in the paper; the disabled Copilot adapter allows a replication on a second harness. |
| Harness-specific telemetry | Vendor-neutral sources (command shims, git diff, container stats, oracle) give comparable metrics; vendor sources are mapped to a common schema. |
| Manipulation failure (multi-agent condition never delegates) | `subagent_invocations` is recorded for every trial; report the delegation rate per cell and run a sensitivity analysis that excludes non-delegating M-trials. |
| Automated review matching | Line proximity plus keywords is conservative. Manually adjudicate unmatched findings (or use two LLM judges plus a human sample) and report agreement (Cohen's κ). |
| Single repository | State it as a limitation, or add a second Java repository (e.g. a Spring Boot service) via per-task `repo:` overrides. |

## 5. Measures

**Primary outcome:** `resolved` (all oracle checks pass) per trial.

**Secondary outcomes:** partial score (fraction of checks passed), cost (USD), input/output/cache tokens, wall-clock time, tool calls (total and by
tool), sub-agent invocations (count and per role), test runs, failed test runs, build time,
time to first edit, time to first green test, diff size (files and lines), coverage and
mutant kill rate (test generation), review precision and recall, and peak memory.

**Telemetry sources per trial** (`results/<exp>/trials/<id>/`):

| File | Source | Content |
|---|---|---|
| `out/transcript.jsonl` | CLI event stream, timestamped on arrival | every message, tool call, sub-agent call, usage |
| `results/otel/*.jsonl` | OpenTelemetry → collector | Claude Code: `api_request`/`tool_result` events, token/cost metrics, spans (beta) |
| `out/commands.jsonl` | PATH shims (vendor-neutral) | every `mvn`/`git`/`java` call: argv, exit code, duration |
| `out/test_results.jsonl` | `mvn` shim, surefire XML | per test run: tests, failures, errors, failing test names, per-class results (red → green trajectory) |
| `out/hooks.jsonl` | Claude Code hooks (`--settings`, outside the workspace) | every tool call with start/end time and the (sub-)agent that made it, sub-agent start/stop, context compactions, session start/end |
| `out/snapshots/NNNN.patch` | hooks + private git index | the workspace diff after every file-changing tool call: replay and re-grade any point of a trial |
| `out/sessions/` | Claude Code session store | the CLI's own transcripts, including one per sub-agent |
| `results/egress/egress.jsonl` | logging egress proxy | every outbound connection attempt: host, allowed/refused, bytes, trial id |
| `resources.jsonl` | `docker stats` | CPU and memory over time |
| `out/agent.patch` | git | final diff of the agent's work |
| `grade.json` | oracle | per-check results, test results, coverage, mutants, review matching |
| `metrics.json` | `bench collect` | the normalised union of the above |

## 6. Analysis plan (pre-register this)

1. Resolve rate per cell with Wilson 95% CIs (`summary_cells.csv`).
2. Paired contrasts with tasks as the resampling unit (bootstrap, 5,000 resamples):
   S1−S0, M0−S0, M1−S1, M1−M0, M0−S1.
3. Logistic regression `resolved ~ multi * playbooks + C(task)`, with task-clustered standard errors. With enough tasks, prefer a GLMM
   with random intercepts for task (`lme4::glmer` in R, or Bayesian `brms`).
4. Cost-effectiveness: cost per resolved task; a Pareto plot of tokens against success.
5. Breakdown by scenario (bug fix, feature, refactor, test generation, review).
6. Multiple comparisons: Holm correction across the five planned contrasts.
7. **Power.** Detecting a 15-point difference (for example 50% → 65%) at α = .05 with 80%
   power needs about 170 trials per cell when trials are independent. Clustering by task
   increases this, so scale **tasks** rather than repetitions. Run the pilot, estimate the
   between-task variance, then size the main study.

## 7. Reporting checklist

- [ ] CLI versions, model ids, reasoning effort, dates of the campaign
- [ ] Exact condition files (publish `conditions/`) and prompts (`tasks/*/prompt.md`)
- [ ] Oracle validation table
- [ ] Delegation rate in M-conditions (manipulation check)
- [ ] Contamination flags and tamper flags, with handling
- [ ] Raw `trials.csv` and transcripts (check licences and terms of service before publishing transcripts)
- [ ] Total spend
