"""LinkedIn carousel: square slides in one PDF (LinkedIn shows an uploaded PDF as a swipeable document).

usage: python3 paper/linkedin/make_carousel.py <trials.csv> <overhead.png> <out.pdf>
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch

trials, overhead_png, out = sys.argv[1:4]
INK, INK2, MUTED, LINE = "#191919", "#555555", "#8a8a8a", "#e4e4e4"
SINGLE, MULTI = "#257de0", "#f47230"
BG = "#ffffff"
URL = "github.com/jpiaggio/agents-vs-playbooks-pilot"
N = 7
plt.rcParams.update({"font.family": "sans-serif", "text.color": INK})

d = pd.read_csv(trials)
cells = d.groupby("condition")[["ai_units", "wall_s"]].mean()


def slide(i, kicker=None):
    fig = plt.figure(figsize=(8, 8), facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_axis_off(); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    if kicker:
        ax.text(0.08, 0.9, kicker.upper(), fontsize=13, color=MULTI, fontweight="bold")
    ax.text(0.08, 0.05, "Juan Piaggio · Agents vs. Playbooks", fontsize=11, color=MUTED)
    ax.text(0.92, 0.05, f"{i}/{N}", fontsize=11, color=MUTED, ha="right")
    return fig, ax


def h(ax, y, text, size=34, color=INK, weight="bold", x=0.08, **kw):
    ax.text(x, y, text, fontsize=size, color=color, fontweight=weight, va="top", linespacing=1.2, **kw)


pages = []

# 1 - title
fig, ax = slide(1)
h(ax, 0.78, "Do AI coding agents\nneed sub-agents?", 46)
h(ax, 0.52, "A controlled experiment on\nGitHub Copilot CLI: 64 runs on a\nreal 100k-line Java codebase.", 22, INK2, "normal")
h(ax, 0.22, "Swipe for the results →", 18, MULTI)
pages.append(fig)

# 2 - setup
fig, ax = slide(2, "The setup")
h(ax, 0.84, "Same model, tools and limits.\nOnly the structure changes.", 28)
grid = [("S0", "One agent", "no guidance", SINGLE), ("S1", "One agent", "+ playbooks", SINGLE),
        ("M0", "Orchestrator +\n4 sub-agents", "no guidance", MULTI), ("M1", "Orchestrator +\n4 sub-agents", "+ playbooks", MULTI)]
for k, (code, arch, guide, col) in enumerate(grid):
    x, y = 0.08 + (k % 2) * 0.43, 0.45 - (k // 2) * 0.2 + 0.08
    ax.add_patch(FancyBboxPatch((x, y), 0.4, 0.17, boxstyle="round,pad=0,rounding_size=0.015",
                                fc="#f6f6f6", ec=LINE, lw=1))
    ax.add_patch(FancyBboxPatch((x, y), 0.012, 0.17, boxstyle="square,pad=0", fc=col, ec=col))
    ax.text(x + 0.04, y + 0.135, code, fontsize=14, color=MUTED, fontweight="bold", va="top")
    ax.text(x + 0.04, y + 0.095, arch, fontsize=15, color=INK, fontweight="bold", va="top", linespacing=1.1)
    ax.text(x + 0.25, y + 0.135, guide, fontsize=13, color=INK2, va="top")
h(ax, 0.2, "4 tasks: bug fix, feature, refactoring, test generation.\nHidden tests grade every run. 4 runs per cell.", 15, INK2, "normal")
pages.append(fig)

# 3 - success
fig, ax = slide(3, "Result 1: success")
h(ax, 0.8, "64 / 64", 120, INK)
h(ax, 0.5, "Every configuration solved\nevery task.", 30)
h(ax, 0.3, "Sub-agents didn't raise the success rate.\nNeither did playbooks. (These tasks were\nwithin reach of a single agent.)", 17, INK2, "normal")
pages.append(fig)

# 4 - cost
fig, ax = slide(4, "Result 2: cost")
r_ai = cells.loc["M0", "ai_units"] / cells.loc["S0", "ai_units"]
r_wall = cells.loc["M0", "wall_s"] / cells.loc["S0", "wall_s"]
h(ax, 0.84, f"Sub-agents used {r_ai:.0f}× the\ncompute and took {r_wall:.1f}× as long.", 28)
cax = fig.add_axes([0.08, 0.18, 0.84, 0.44])
order = ["S0", "S1", "M0", "M1"]
names = ["One agent", "One agent\n+ playbooks", "Sub-agents", "Sub-agents\n+ playbooks"]
vals = [cells.loc[c, "ai_units"] for c in order]
cols = [SINGLE, SINGLE, MULTI, MULTI]
cax.bar(range(4), vals, color=cols, width=0.62)
for k, v in enumerate(vals):
    cax.text(k, v + 0.8, f"{v:.1f}", ha="center", fontsize=15, color=INK, fontweight="bold")
cax.set_xticks(range(4), names, fontsize=12, color=INK)
cax.set_yticks([]); cax.set_ylim(0, max(vals) * 1.18)
for s in ("top", "right", "left"):
    cax.spines[s].set_visible(False)
cax.spines["bottom"].set_color(LINE); cax.tick_params(axis="x", length=0)
ax.text(0.08, 0.66, "Mean Copilot AI units per run", fontsize=13, color=INK2)
pages.append(fig)

# 5 - overhead grows
fig, ax = slide(5, "Result 3: it scales with the task")
h(ax, 0.84, "The bigger the task,\nthe bigger the overhead.", 28)
img = mpimg.imread(overhead_png)
iax = fig.add_axes([0.02, 0.1, 0.96, 0.62]); iax.imshow(img); iax.set_axis_off()
pages.append(fig)

# 6 - playbooks
fig, ax = slide(6, "Result 4: playbooks")
h(ax, 0.84, "Playbooks changed how the\nagent works, not what it costs.", 28)
for k, (big, small) in enumerate([("1.2×", "compute"), ("1.9×", "test runs")]):
    x = 0.08 + k * 0.43
    h(ax, 0.6, big, 78, INK, x=x)
    h(ax, 0.38, small, 22, INK2, "normal", x=x)
h(ax, 0.27, "A single agent with an AGENTS.md and five playbooks\nran the tests about twice as often, at almost no extra cost.", 15, INK2, "normal")
pages.append(fig)

# 7 - takeaway
fig, ax = slide(7, "Takeaway")
h(ax, 0.84, "Start with one agent and\ngood playbooks.", 30)
h(ax, 0.63, "Add sub-agents when the work is big and\nparallel enough to pay for the hand-offs.", 18, INK, "normal")
h(ax, 0.47, "Caveat: a pilot. 4 tasks, all solved, so it can't\nyet say whether either helps on harder tasks.", 15, INK2, "normal")
h(ax, 0.3, "Paper, data and code (open):", 15, INK2, "normal")
h(ax, 0.25, URL, 17, SINGLE)
pages.append(fig)

with PdfPages(out) as pdf:
    for f in pages:
        pdf.savefig(f, facecolor=BG)
print(f"{len(pages)} slides -> {out}")
