"""Cohort-level load / fairness analysis (rho = 0).

    python make_fairness.py  -> paper/figures/fairness.pdf, fairness_table.tex, numbers_fair.tex
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from examopt.data import build_instance, load_draft
from examopt.greedy import greedy
from examopt.milp import solve_milp
from examopt.rooms import RoomOracle
from examopt.validator import validate

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
OUT = ROOT.parent / "paper" / "figures"
DRAFT = ROOT.parent / "docs" / "CSE-TR (1).xlsx"
inst = build_instance(0.0)
orc = RoomOracle(inst)
g = greedy(inst, orc)
m, _ = solve_milp(inst, time_limit=60, start=g, oracle=orc)
best = {e: (v[0], v[1]) for e, v in json.load(open(RES / "best_schedule.json", encoding="utf-8")).items()}
scheds = {"Draft": load_draft(str(DRAFT)), "Greedy": g, "MILP": m, "SA": best}
for k, s in scheds.items():
    if k != "Draft":
        assert validate(inst, s)["is_feasible"], k


def cohort_metrics(s, y):
    """Metrics for the compulsory core of year y (electives counted for years 3-4)."""
    ts = sorted(s[e][0] for e in inst.exams if inst.year[e] == y)
    days = [inst.day(t) for t in ts]
    per_day = np.bincount(days, minlength=9)
    gaps = np.diff(ts)
    back = sum(1 for a, b in zip(ts, ts[1:]) if b - a == 1 and inst.day(a) == inst.day(b))
    pen = sum(k * 0 for k in [0])
    pen = sum(inst.K.get((i, j), 0) * (2 ** (5 - abs(s[i][0] - s[j][0])) if 1 <= abs(s[i][0] - s[j][0]) <= 5 else 0)
              for i in inst.exams for j in inst.exams
              if (i, j) in inst.K and inst.year[i] == y and inst.year[j] == y)
    return {"max_day": int(per_day.max()), "min_gap": int(gaps.min()), "back": back,
            "mean_gap_days": float(np.diff(days).mean()), "P": pen / 100}


rows, data = [], {}
for k, s in scheds.items():
    data[k] = [cohort_metrics(s, y) for y in (1, 2, 3, 4)]
    for y, r in zip((1, 2, 3, 4), data[k]):
        rows.append(f"{k} & {y} & {r['max_day']} & {r['min_gap']} & {r['back']} & "
                    f"{r['mean_gap_days']:.2f} & {r['P']:.0f} \\\\")
    rows.append("\\midrule" if k != "SA" else "")
(OUT / "fairness_table.tex").write_text(
    "\\begin{tabular}{lcrrrrr}\\toprule\nsched. & yr & max/day & min gap & b2b & gap (d) & $P_y$\\\\\\midrule\n"
    + "\n".join(r for r in rows if r) + "\n\\bottomrule\\end{tabular}\n", encoding="utf-8")

fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.1))
x = np.arange(4); w = .2
col = {"Draft": "#bbb", "Greedy": "#666", "MILP": "#d98c3a", "SA": "#2b7bba"}
for i, (k, d) in enumerate(data.items()):
    axs[0].bar(x + (i - 1.5) * w, [r["P"] for r in d], w, color=col[k], label=k)
    axs[1].bar(x + (i - 1.5) * w, [r["mean_gap_days"] for r in d], w, color=col[k])
for a, lab in zip(axs, (r"cohort penalty $P_y$ (per student)", "mean gap between exams (days)")):
    a.set_xticks(x, [f"Y{y}" for y in (1, 2, 3, 4)]); a.set_ylabel(lab, fontsize=7); a.grid(alpha=.3, axis="y")
axs[0].legend(fontsize=6)
fig.tight_layout(); fig.savefig(OUT / "fairness.pdf")

sa_p = [r["P"] for r in data["SA"]]; dr_p = [r["P"] for r in data["Draft"]]
sa_max = max(sa_p)
(OUT / "numbers_fair.tex").write_text(
    f"\\newcommand{{\\SAworstCohort}}{{{sa_max:.0f}}}\n"
    f"\\newcommand{{\\SAworstYear}}{{{sa_p.index(sa_max) + 1}}}\n"
    f"\\newcommand{{\\SAbestCohort}}{{{min(sa_p):.0f}}}\n"
    f"\\newcommand{{\\DraftworstCohort}}{{{max(dr_p):.0f}}}\n"
    f"\\newcommand{{\\SAbackTotal}}{{{sum(r['back'] for r in data['SA'])}}}\n"
    f"\\newcommand{{\\DraftbackTotal}}{{{sum(r['back'] for r in data['Draft'])}}}\n", encoding="utf-8")
for k, d in data.items():
    print(k, d)
