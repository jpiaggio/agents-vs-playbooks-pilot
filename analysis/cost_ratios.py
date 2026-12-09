"""Cost and process contrasts as ratios (Table 3 of the paper).

usage: python3 analysis/cost_ratios.py data/report/trials.csv

For each contrast A/B and metric: per-task ratio of cell means, geometric mean over tasks,
and a 95% bootstrap interval resampling tasks (5,000 resamples, fixed seed).
"""
import sys

import numpy as np
import pandas as pd

METRICS = ["ai_units", "total_input_tokens", "output_tokens", "wall_s", "tool_calls", "test_runs"]
CONTRASTS = [("S1", "S0"), ("M0", "S0"), ("M1", "S1"), ("M1", "M0"), ("M0", "S1")]

d = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "data/report/trials.csv")
rng = np.random.default_rng(20261206)
means = d.groupby(["task", "condition"])[METRICS].mean()
tasks = d.task.unique()

print("Cell means")
print(d.groupby("condition")[METRICS].mean().round(1).to_string())
print("\nRatios: geometric mean over tasks [95% bootstrap CI over tasks]")
for a, b in CONTRASTS:
    cells = []
    for m in METRICS:
        r = np.log(means.xs(a, level="condition")[m] / means.xs(b, level="condition")[m])
        bs = [np.exp(r.loc[rng.choice(tasks, len(tasks))].mean()) for _ in range(5000)]
        cells.append(f"{m} {np.exp(r.mean()):.2f} [{np.percentile(bs, 2.5):.2f}, {np.percentile(bs, 97.5):.2f}]")
    print(f"{a}/{b}: " + " | ".join(cells))
