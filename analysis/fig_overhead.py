"""Figure 1: sub-agent compute overhead by task (AI units, S0 vs M0).

usage: python3 analysis/fig_overhead.py data/report/trials.csv paper/figures/fig_overhead.pdf
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

SINGLE, MULTI = "#257de0", "#f47230"          # categorical slots 1 and 2 (validated)
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
LABELS = {"bugfix-abbreviate-middle": "Bug fix (one line)", "refactor-abbreviator": "Refactoring",
          "testgen-charsetutils": "Test generation", "feature-range-span": "Feature"}

d = pd.read_csv(sys.argv[1])
m = d[d.condition.isin(["S0", "M0"])].groupby(["task", "condition"]).ai_units.mean().unstack()
m["ratio"] = m.M0 / m.S0
m = m.sort_values("ratio")                     # smallest overhead first (top after invert_yaxis)

plt.rcParams.update({"font.family": "sans-serif", "font.size": 11, "text.color": INK,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK})
fig, ax = plt.subplots(figsize=(7, 3.6))
h, gap = 0.34, 0.03
for i, (task, r) in enumerate(m.iterrows()):
    y = i
    for val, off, col in ((r.S0, -(h / 2 + gap / 2), SINGLE), (r.M0, h / 2 + gap / 2, MULTI)):
        ax.barh(y + off, val, height=h, color=col, edgecolor="white", linewidth=0)
        ax.text(val + 0.8, y + off, f"{val:.1f}", va="center", fontsize=9.5, color=INK2)
    ax.text(m[["S0", "M0"]].values.max() * 1.13, y, f"{r.ratio:.1f}×", va="center",
            ha="left", fontsize=12, fontweight="bold", color=INK)
ax.set_yticks(range(len(m)), [LABELS.get(t, t) for t in m.index])
ax.invert_yaxis()
ax.set_xlim(0, m[["S0", "M0"]].values.max() * 1.25)
ax.set_xticks(range(0, int(m[["S0", "M0"]].values.max()) + 1, 10))
ax.set_xlabel("Copilot AI units per trial (mean of 4 runs)")
ax.grid(axis="x", color=GRID, linewidth=0.8)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.tick_params(axis="y", length=0)
ax.text(m[["S0", "M0"]].values.max() * 1.13, -0.75, "overhead", fontsize=9.5, color=INK2, ha="left")
ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=SINGLE), plt.Rectangle((0, 0), 1, 1, color=MULTI)],
          labels=["Single agent (S0)", "Orchestrator + sub-agents (M0)"], loc="lower center",
          bbox_to_anchor=(0.45, 1.02), ncol=2, frameon=False, fontsize=10)
fig.tight_layout()
for out in sys.argv[2:]:
    fig.savefig(out, dpi=220, bbox_inches="tight")
