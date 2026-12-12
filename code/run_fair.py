"""Minimax-fairness experiment (rho = 0): f = lam * max_y P_y + P.

    python run_fair.py -> results/fair.csv, paper/figures/{fair_pareto.pdf, fair_table.tex, numbers_minimax.tex}
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from examopt.data import build_instance
from examopt.fair import fair_sa
from examopt.greedy import greedy
from examopt.rooms import RoomOracle
from examopt.validator import validate

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"; OUT = ROOT.parent / "paper" / "figures"
LAMS = [0, 1, 4, 16, 64, 1000]
inst = build_instance(0.0)
orc = RoomOracle(inst)
g = greedy(inst, orc)
rows = []
for lam in LAMS:
    for sd in range(10):
        s, st = fair_sa(inst, g, lam=lam, iters=20000, seed=sd, oracle=orc)
        v = validate(inst, s)
        assert v["is_feasible"], v["hard_violations"]
        rows.append({"lam": lam, "seed": sd, "P": st["P"], "maxPy": max(st["P_y"]),
                     **{f"P{y+1}": p for y, p in enumerate(st["P_y"])},
                     "same_day": v["score"]["same_day_pairs"]})
    print("lam", lam, flush=True)
df = pd.DataFrame(rows); df.to_csv(RES / "fair.csv", index=False)

fig, ax = plt.subplots(figsize=(3.4, 2.5))
for lam, gr in df.groupby("lam"):
    ax.scatter(gr.maxPy / 100, gr.P / 400, s=12, alpha=.6, label=f"$\\lambda$={lam}")
ax.set_xlabel(r"worst cohort $\max_y P_y$ (per student)"); ax.set_ylabel(r"total $P/|U|$")
ax.legend(fontsize=6); ax.grid(alpha=.3); fig.tight_layout(); fig.savefig(OUT / "fair_pareto.pdf")

agg = df.groupby("lam").mean(numeric_only=True)
lines = [f"{lam} & {r.P/400:.2f} & {r.maxPy/100:.1f} & " + " & ".join(f"{r[f'P{y}']/100:.1f}" for y in (1, 2, 3, 4))
         + f" & {r.same_day/100:.1f} \\\\" for lam, r in agg.iterrows()]
(OUT / "fair_table.tex").write_text(
    "\\begin{tabular}{rrrrrrrr}\\toprule\n$\\lambda$ & $P/|U|$ & $\\max P_y$ & $P_1$ & $P_2$ & $P_3$ & $P_4$ & s-d\\\\\\midrule\n"
    + "\n".join(lines) + "\n\\bottomrule\\end{tabular}\n", encoding="utf-8")
b, f = agg.loc[0], agg.loc[LAMS[-1]]
(OUT / "numbers_minimax.tex").write_text(
    f"\\newcommand{{\\MMbaseMax}}{{{b.maxPy/100:.1f}}}\n\\newcommand{{\\MMfairMax}}{{{f.maxPy/100:.1f}}}\n"
    f"\\newcommand{{\\MMbaseP}}{{{b.P/400:.2f}}}\n\\newcommand{{\\MMfairP}}{{{f.P/400:.2f}}}\n"
    f"\\newcommand{{\\MMmaxDrop}}{{{100*(1-f.maxPy/b.maxPy):.1f}}}\n"
    f"\\newcommand{{\\MMPrise}}{{{100*(f.P/b.P-1):.1f}}}\n", encoding="utf-8")
print(agg.round(1).to_string())
