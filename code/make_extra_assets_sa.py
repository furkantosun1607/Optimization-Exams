"""SA sensitivity + MILP time scaling figures/tables (run after make_extra_assets.py)."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
OUT = ROOT.parent / "paper" / "figures"
nums = []

e = pd.read_csv(RES / "extra_sa.csv")
fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.1))
for a, k, lab in zip(axs, ("budget", "p0", "nbhd"), ("iterations", r"$p_0$", "neighbourhood")):
    s = e[e.exp == k]
    vals = list(dict.fromkeys(s.value))
    a.boxplot([s[s.value == v].P / 400 for v in vals], showfliers=False)
    a.set_xticks(range(1, len(vals) + 1), [str(v) for v in vals], fontsize=6)
    a.set_xlabel(lab, fontsize=7); a.grid(alpha=.3)
axs[0].set_ylabel(r"$P/|U|$"); fig.tight_layout(); fig.savefig(OUT / "sa_sensitivity.pdf")
rows = []
for (k, v), g in e.groupby(["exp", "value"], sort=False):
    rows.append(f"{k} & {v} & {g.P.mean()/400:.2f} & {g.P.min()/400:.2f} & "
                f"{100*g.acc_rate.mean():.1f} & {100*g.infeas_rate.mean():.1f} & {g.time.mean():.2f} \\\\")
(OUT / "sa_table.tex").write_text(
    "\\begin{tabular}{llrrrrr}\\toprule\nexp. & value & mean & min & acc.\\% & infeas.\\% & s\\\\\\midrule\n"
    + "\n".join(rows) + "\n\\bottomrule\\end{tabular}\n", encoding="utf-8")
nums.append(f"\\newcommand{{\\SAinfeas}}{{{100*e[e.exp=='nbhd'].infeas_rate.mean():.1f}}}")

em = RES / "extra_milp.csv"
if em.exists():
    m = pd.read_csv(em)
    fig, ax = plt.subplots(figsize=(3.4, 2.2))
    ax.plot(m.time_limit, m.P / 400, "d-", c="#d98c3a", label="MILP incumbent")
    ax.plot(m.time_limit, m.bound / 400, "k--", label="dual bound")
    ax.axhline(e[(e.exp == "budget") & (e.value == "20000")].P.mean() / 400 if e.value.dtype == object
               else e[(e.exp == "budget") & (e.value == 20000)].P.mean() / 400, c="#2b7bba", label="SA mean (20k)")
    ax.set_xlabel("time limit (s)"); ax.set_ylabel(r"$P/|U|$"); ax.legend(fontsize=6)
    ax.grid(alpha=.3); fig.tight_layout(); fig.savefig(OUT / "milp_scaling.pdf")
    nums.append(f"\\newcommand{{\\MilpBestLong}}{{{m.P.min()/400:.2f}}}")
    nums.append(f"\\newcommand{{\\MilpMaxTL}}{{{int(m.time_limit.max())}}}")
else:
    print("extra_milp.csv not yet available")
with open(OUT / "numbers_extra.tex", "a", encoding="utf-8") as fh:
    fh.write("\n".join(nums) + "\n")
print("part 2 done")
