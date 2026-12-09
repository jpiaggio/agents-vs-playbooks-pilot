"""Aggregate trial results into tables, statistics and figures for the paper.

usage: python3 analysis/analyze.py results/<experiment-name>
needs: pandas; optional: statsmodels (regression), matplotlib (figures)

Outputs in <results>/report/:
  trials.csv            one row per trial (outcome + telemetry), the dataset to publish
  summary_cells.csv     harness x condition: resolve rate (Wilson 95% CI), cost, tokens, time
  summary_scenario.csv  harness x condition x scenario resolve rates
  effects.txt           paired bootstrap contrasts + logistic regression (task fixed effects, task-clustered SEs)
  fig_*.png             figures
"""
import json
import math
import sys
from pathlib import Path

import pandas as pd

root = Path(sys.argv[1])
rep = root / "report"
rep.mkdir(exist_ok=True)


def load(p):
    try:
        return json.loads(p.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


rows = []
for t in sorted((root / "trials").glob("*")):
    meta, g, m = load(t / "trial.json"), (load(t / "grade.json") or load(t / "out" / "grade.json")), load(t / "metrics.json")
    if not meta or not g:
        continue
    h = m.get("headline", {})
    rows.append({
        "trial_id": meta["trial_id"], "harness": meta["harness"], "model": meta.get("model"),
        "condition": meta["condition"], "architecture": meta.get("architecture"), "playbooks": meta.get("playbooks"),
        "task": meta["task"], "scenario": meta["scenario"], "difficulty": meta.get("difficulty"), "rep": meta["rep"],
        "resolved": int(bool(g.get("resolved"))), "score": g.get("score"),
        "agent_exit": meta.get("agent_exit"), "timed_out": meta.get("agent_exit") == 124,
        "contaminated": bool(meta.get("contamination_flags")),
        "tampered": bool(g.get("tamper", {}).get("forbidden_files_changed")),
        "wall_s": m.get("wall_s"), "cost_usd": h.get("cost_usd"), "premium_requests": h.get("premium_requests"), "ai_units": h.get("ai_units"),
        "input_tokens": h.get("input_tokens"), "output_tokens": h.get("output_tokens"),
        "cache_read_tokens": h.get("cache_read_tokens"), "cache_write_tokens": h.get("cache_write_tokens"),
        "total_input_tokens": h.get("total_input_tokens"),
        "tool_calls": h.get("tool_calls"), "subagent_invocations": h.get("subagent_invocations"),
        "test_runs": h.get("test_runs"), "build_time_s": h.get("build_time_s"),
        "time_to_first_edit_s": h.get("time_to_first_edit_s"),
        "time_to_first_green_test_s": h.get("time_to_first_green_test_s"),
        "diff_files": g.get("diff", {}).get("files_changed"), "diff_lines": (g.get("diff", {}).get("insertions") or 0) + (g.get("diff", {}).get("deletions") or 0),
        "coverage_line": g.get("coverage", {}).get("line"), "coverage_branch": g.get("coverage", {}).get("branch"),
        "mutant_kill_rate": g.get("mutation", {}).get("kill_rate"),
        "review_recall": g.get("review", {}).get("recall"), "review_precision": g.get("review", {}).get("precision"),
        "mem_mb_max": m.get("resources", {}).get("mem_mb_max"),
        "tool_failures": h.get("tool_failures"), "compactions": h.get("compactions"),
        "subagent_time_s": h.get("subagent_time_s"), "snapshots": h.get("snapshots"),
        "test_runs_with_failures": h.get("test_runs_with_failures"), "build_errors": h.get("build_errors"),
        "first_all_green_s": h.get("first_all_green_s"), "egress_denied": h.get("egress_denied"),
    })
df = pd.DataFrame(rows)
if df.empty:
    sys.exit(f"no graded trials under {root}")
df.to_csv(rep / "trials.csv", index=False)
print(f"{len(df)} trials loaded")
excluded = df[df.contaminated]
if len(excluded):
    print(f"WARNING: {len(excluded)} trials flagged for possible contamination (see contamination_flags). Kept, but report them.")


def wilson(k, n, z=1.96):
    if n == 0:
        return (float("nan"),) * 3
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    hw = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return p, c - hw, c + hw


def cell_summary(g):
    k, n = g.resolved.sum(), len(g)
    p, lo, hi = wilson(k, n)
    return pd.Series({
        "n": n, "resolved": k, "resolve_rate": round(p, 3), "ci95_lo": round(lo, 3), "ci95_hi": round(hi, 3),
        "mean_score": round(g.score.mean(), 3),
        "median_cost_usd": g.cost_usd.median(), "median_premium_requests": g.premium_requests.median(), "median_ai_units": g.ai_units.median(),
        "median_total_input_tokens": g.total_input_tokens.median(), "median_output_tokens": g.output_tokens.median(),
        "median_wall_s": g.wall_s.median(), "median_tool_calls": g.tool_calls.median(),
        "median_subagents": g.subagent_invocations.median(), "median_test_runs": g.test_runs.median(),
        "timeouts": int(g.timed_out.sum()),
        "cost_per_resolved_usd": round(g.cost_usd.sum() / k, 3) if k and g.cost_usd.notna().any() else None,
    })


cells = df.groupby(["harness", "condition"]).apply(cell_summary).reset_index()
cells.to_csv(rep / "summary_cells.csv", index=False)
print("\n== Harness x condition\n", cells.to_string(index=False))
scen = df.groupby(["harness", "condition", "scenario"]).resolved.agg(["mean", "count"]).round(3).reset_index()
scen.to_csv(rep / "summary_scenario.csv", index=False)

# ---- effects
lines = []


def paired_bootstrap(a_cond, b_cond, metric="resolved", B=5000, seed=1):
    """Difference in mean metric (b - a), resampling tasks (the unit of generalisation)."""
    import random
    rnd = random.Random(seed)
    out = {}
    for h, d in df.groupby("harness"):
        per_task = d.groupby(["task", "condition"])[metric].mean().unstack()
        if a_cond not in per_task or b_cond not in per_task:
            continue
        diffs = (per_task[b_cond] - per_task[a_cond]).dropna().tolist()
        if not diffs:
            continue
        boots = sorted(sum(rnd.choice(diffs) for _ in diffs) / len(diffs) for _ in range(B))
        out[h] = (sum(diffs) / len(diffs), boots[int(0.025 * B)], boots[int(0.975 * B)], len(diffs))
    return out


for a, b, label in [("S0", "S1", "playbooks (single)"), ("S0", "M0", "multi-agent (no playbooks)"),
                    ("S1", "M1", "multi-agent (with playbooks)"), ("M0", "M1", "playbooks (multi)"),
                    ("S1", "M0", "multi-agent vs playbooks")]:
    for metric in ("resolved", "cost_usd", "wall_s"):
        for h, (mean, lo, hi, n) in paired_bootstrap(a, b, metric).items():
            lines.append(f"{h:8s} {label:32s} {metric:9s} {b}-{a}: {mean:+.3f}  95% CI [{lo:+.3f}, {hi:+.3f}]  (tasks={n})")

try:
    import statsmodels.formula.api as smf
    d = df.copy()
    d["multi"] = (d.architecture == "multi").astype(int)
    d["pb"] = d.playbooks.astype(int)
    for h, dh in d.groupby("harness"):
        if dh.task.nunique() < 2:
            continue
        mod = smf.logit("resolved ~ multi * pb + C(task)", data=dh).fit(
            disp=False, cov_type="cluster", cov_kwds={"groups": pd.factorize(dh.task)[0]})
        lines.append(f"\n== Logistic regression, harness={h} (task fixed effects, task-clustered SE)\n"
                     + mod.summary2().tables[1].loc[["multi", "pb", "multi:pb"]].round(3).to_string())
    if d.harness.nunique() > 1:
        mod = smf.logit("resolved ~ multi * pb + C(harness) + C(task)", data=d).fit(
            disp=False, cov_type="cluster", cov_kwds={"groups": pd.factorize(d.task)[0]})
        lines.append("\n== Pooled logistic regression (harness + task fixed effects)\n"
                     + mod.summary2().tables[1].filter(regex="multi|pb|harness", axis=0).round(3).to_string())
except ImportError:
    lines.append("statsmodels not installed: regression skipped (pip install statsmodels)")
except Exception as e:  # small pilots often have perfect separation
    lines.append(f"regression failed (often perfect separation in small pilots): {e}")

(rep / "effects.txt").write_text("\n".join(lines) + "\n")
print("\n== Effects\n" + "\n".join(lines))

# ---- figures
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    order = ["S0", "S1", "M0", "M1"]
    fig, ax = plt.subplots(figsize=(7, 4))
    hs = sorted(df.harness.unique())
    w = 0.8 / len(hs)
    for i, h in enumerate(hs):
        c = cells[cells.harness == h].set_index("condition").reindex(order)
        x = [j + i * w for j in range(len(order))]
        ax.bar(x, c.resolve_rate, w, label=h,
               yerr=[c.resolve_rate - c.ci95_lo, c.ci95_hi - c.resolve_rate], capsize=3)
    ax.set_xticks([j + w * (len(hs) - 1) / 2 for j in range(len(order))])
    ax.set_xticklabels(["single", "single+playbooks", "multi", "multi+playbooks"])
    ax.set_ylabel("resolve rate (95% Wilson CI)")
    ax.set_ylim(0, 1)
    ax.legend(frameon=False)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(rep / "fig_resolve_rate.png", dpi=200)

    fig, ax = plt.subplots(figsize=(6, 4))
    for (h, c), g in df.groupby(["harness", "condition"]):
        ax.scatter(g.total_input_tokens.median(), g.resolved.mean(), s=40)
        ax.annotate(f"{h}/{c}", (g.total_input_tokens.median(), g.resolved.mean()), fontsize=8, xytext=(4, 2), textcoords="offset points")
    ax.set_xlabel("median total input tokens per trial (incl. cached)")
    ax.set_ylabel("resolve rate")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(rep / "fig_cost_vs_success.png", dpi=200)
    print(f"figures written to {rep}")
except ImportError:
    print("matplotlib not installed: figures skipped")
