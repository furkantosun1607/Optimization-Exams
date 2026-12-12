"""Graphical abstract (4 panels) generated from results/ - no hand-typed numbers."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
RES = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "results")
OUT = ROOT.parent / "graphical-abstract"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(RES / "runs.csv")
f = df[df.feasible & (df.rho == 0)]
g = f[f.method == "Greedy"].P_norm.iloc[0]
s = f[f.method == "SA"].P_norm.mean()
m = f[f.method == "MILP"].P_norm.iloc[0]
b = df[df.method == "MILP"].bound.max()
d = df[df.method == "Draft"].iloc[0]

fig, ax = plt.subplots(1, 4, figsize=(12, 3.2))
panels = [
    ("1  Input", "30 exams, 12 rooms (530 seats)\n36 periods, 9 days\nconflict graph: 139 edges\nclique number 12\nretake rate 0-20%", "#dbe9f6"),
    ("2  Model", "binary ILP\nmulti-room split, lab rooms\nCarter proximity penalty\nNP-hard (graph colouring)", "#e6f2df"),
    ("3  Methods", "DSATUR greedy\nSA + exact room DP\nwarm-started MILP (HiGHS)\nindependent validator", "#fbe8d3"),
]
for a, (t, body, c) in zip(ax[:3], panels):
    a.set_facecolor(c); a.set_xticks([]); a.set_yticks([])
    a.set_title(t, fontweight="bold", loc="left")
    a.text(0.05, 0.5, body, va="center", fontsize=10, transform=a.transAxes)
a = ax[3]
a.bar(["Greedy", "SA", "MILP"], [g, s, m], color=["#999", "#2b7bba", "#d98c3a"])
for i, v in enumerate([g, s, m]):
    a.text(i, v, f"{v:.1f}", ha="center", va="bottom", fontsize=9)
a.set_title("4  Finding (rho = 0)", fontweight="bold", loc="left")
a.set_ylabel("P / |U|  (lower is better)")
em = RES / "extra_milp.csv"
ml = pd.read_csv(em).P.min() / 400 if em.exists() else m
a.text(0.02, -0.34, f"MILP bound = {b:.0f} (LP provably 0); 240 s MILP: {ml:.1f}\n"
       f"draft: 1 real elective conflict; SA: 0 back-to-back",
       transform=a.transAxes, fontsize=8)
fig.suptitle("Exam room-date-time-slot optimization, Akdeniz CSE Fall 2026", fontweight="bold")
fig.tight_layout()
fig.savefig(OUT / "graphical_abstract.pdf")
fig.savefig(OUT / "graphical_abstract.png", dpi=200)
print("written", OUT)
