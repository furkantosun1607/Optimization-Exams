"""Build every paper figure/table from results/ (no hand-edited numbers)."""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
RES = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "results")
OUT = ROOT.parent / "paper" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RES / "runs.csv")
meth = ["Greedy", "SA", "MILP"]
f = df[df.feasible & df.method.isin(meth)]

# F1: proximity penalty vs retake rate
fig, ax = plt.subplots(figsize=(3.4, 2.4))
for m, mk in zip(meth, "osd"):
    g = f[f.method == m].groupby("rho").P_norm.agg(["mean", "std"]).fillna(0)
    ax.errorbar(g.index * 100, g["mean"], yerr=g["std"], marker=mk, capsize=2, label=m)
ax.set_xlabel(r"retake rate $\rho$ (%)"); ax.set_ylabel(r"$P/|U|$")
ax.legend(fontsize=7); ax.grid(alpha=.3); fig.tight_layout()
fig.savefig(OUT / "penalty_vs_rho.pdf")

# F2: SA best-so-far (rho=0)
h = pd.read_csv(RES / "sa_history_rho0.csv")
fig, ax = plt.subplots(figsize=(3.4, 2.4))
for s, g in h.groupby("seed"):
    ax.step(g.t, g.P / 400, where="post", alpha=.6, lw=.8)
milp0 = f[(f.method == "MILP") & (f.rho == 0)].P_norm.iloc[0]
ax.axhline(milp0, ls="--", c="k", lw=1, label="MILP incumbent")
ax.set_xscale("log"); ax.set_xlabel("time (s)"); ax.set_ylabel(r"best $P/|U|$")
ax.legend(fontsize=7); ax.grid(alpha=.3); fig.tight_layout()
fig.savefig(OUT / "sa_convergence.pdf")

# T2: LaTeX results table
rows = []
for (rho, m), g in f.groupby(["rho", "method"]):
    rows.append(f"{rho*100:.0f} & {m} & {len(g)} & {g.P_norm.mean():.2f} & {g.P_norm.min():.2f} & "
                f"{g.same_day.mean():.0f} & {g.W.mean():.0f} & {g.time.mean():.1f} \\\\")
head = ("\\begin{tabular}{rlrrrrrr}\\toprule\n"
        "$\\rho$\\% & method & runs & mean & min & same-day & $W$ & time\\\\\\midrule\n")
(OUT / "results_table.tex").write_text(head + "\n".join(rows) + "\n\\bottomrule\\end{tabular}\n",
                                       encoding="utf-8")
d = df[df.method == "Draft"].iloc[0]
milp = df[df.method == "MILP"]
(OUT / "numbers.tex").write_text(
    f"\\newcommand{{\\DraftP}}{{{d.P_norm:.2f}}}\n"
    f"\\newcommand{{\\DraftViol}}{{{int(d.n_viol)}}}\n"
    f"\\newcommand{{\\MilpVars}}{{{int(milp.n_vars.iloc[0])}}}\n"
    f"\\newcommand{{\\MilpCons}}{{{int(milp.n_cons.iloc[0])}}}\n"
    f"\\newcommand{{\\MilpMaxBound}}{{{milp.bound.max():.1f}}}\n"
    f"\\newcommand{{\\MilpVarsMin}}{{{int(milp.n_vars.min())}}}\n"
    f"\\newcommand{{\\MilpVarsMax}}{{{int(milp.n_vars.max())}}}\n"
    f"\\newcommand{{\\MilpConsMin}}{{{int(milp.n_cons.min())}}}\n"
    f"\\newcommand{{\\MilpConsMax}}{{{int(milp.n_cons.max())}}}\n"
    f"\\newcommand{{\\MilpTmin}}{{{milp.time.min():.1f}}}\n"
    f"\\newcommand{{\\MilpTmax}}{{{milp.time.max():.1f}}}\n"
    f"\\newcommand{{\\MilpTmean}}{{{milp.time.mean():.1f}}}\n"
    f"\\newcommand{{\\SATmean}}{{{f[f.method=='SA'].time.mean():.2f}}}\n"
    f"\\newcommand{{\\SATmax}}{{{f[f.method=='SA'].time.max():.1f}}}\n"
    f"\\newcommand{{\\SAgainZero}}{{{100*(1-f[(f.method=='SA')&(f.rho==0)].P.mean()/f[(f.method=='Greedy')&(f.rho==0)].P.iloc[0]):.1f}}}\n",
    encoding="utf-8")
print("assets written to", OUT)
