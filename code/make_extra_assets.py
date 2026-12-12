"""Extra paper figures/tables (graph, rho boxes, instances, day load, best timetable)."""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd

from examopt.data import DAYS, build_instance, load_draft
from examopt.validator import validate

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
OUT = ROOT.parent / "paper" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
DRAFT = ROOT.parent / "docs" / "CSE-TR (1).xlsx"
inst = build_instance(0.0)

# F3: conflict graph
G = nx.Graph(); G.add_nodes_from(inst.exams); G.add_edges_from(inst.K)
pos = nx.spring_layout(G, seed=3)
fig, ax = plt.subplots(figsize=(3.4, 3.0))
nx.draw_networkx_edges(G, pos, ax=ax, alpha=.15, width=.5)
cols = {1: "#1f77b4", 2: "#2ca02c", 3: "#ff7f0e", 4: "#d62728"}
for el, shp in ((False, "o"), (True, "s")):
    ns = [e for e in inst.exams if inst.elective[e] == el]
    nx.draw_networkx_nodes(G, pos, nodelist=ns, node_shape=shp, node_size=60, ax=ax,
                           node_color=[cols[inst.year[e]] for e in ns])
for y, c in cols.items():
    ax.scatter([], [], c=c, label=f"year {y}")
ax.scatter([], [], marker="s", c="gray", label="elective")
ax.legend(fontsize=6, loc="lower left"); ax.axis("off"); fig.tight_layout()
fig.savefig(OUT / "conflict_graph.pdf")

# F4: box plots per rho
df = pd.read_csv(RES / "runs.csv"); f = df[df.feasible]
rhos = sorted(f.rho.unique()); w = .25
fig, ax = plt.subplots(figsize=(3.4, 2.4))
for k, (m, c) in enumerate((("Greedy", "#999"), ("SA", "#2b7bba"), ("MILP", "#d98c3a"))):
    data = [f[(f.method == m) & (f.rho == r)].P_norm for r in rhos]
    bp = ax.boxplot(data, positions=np.arange(len(rhos)) + (k - 1) * w, widths=w * .9,
                    patch_artist=True, showfliers=False)
    for b in bp["boxes"]:
        b.set_facecolor(c)
    ax.plot([], [], c=c, lw=6, label=m)
ax.set_xticks(range(len(rhos)), [f"{r*100:.0f}" for r in rhos])
ax.set_xlabel(r"$\rho$ (%)"); ax.set_ylabel(r"$P/|U|$"); ax.legend(fontsize=6)
ax.grid(alpha=.3); fig.tight_layout(); fig.savefig(OUT / "box_rho.pdf")

# T3: instance statistics
rows = []
for r in rhos:
    sub = df[(df.rho == r) & (df.method == "Greedy")]
    rows.append(f"{r*100:.0f} & {len(sub)} & {sub.n_edges.mean():.1f} & {(sub.n_edges/435).mean():.3f} \\\\")
(OUT / "instances_table.tex").write_text(
    "\\begin{tabular}{rrrr}\\toprule\n$\\rho$\\% & inst. & $|A|$ & density\\\\\\midrule\n"
    + "\n".join(rows) + "\n\\bottomrule\\end{tabular}\n", encoding="utf-8")

# F5 + T4: cohort day load, draft vs best SA; best timetable
def day_load(s):
    L = np.zeros((4, len(DAYS)))
    for e, (t, _) in s.items():
        L[inst.year[e] - 1, inst.day(t)] += 1
    return L

nums = []
best = {e: (v[0], v[1]) for e, v in json.load(open(RES / "best_schedule.json", encoding="utf-8")).items()}
scheds = {"Draft": load_draft(str(DRAFT)), "Best SA": best}
fig, axs = plt.subplots(1, 2, figsize=(7.0, 1.9), sharey=True)
for a, (k, s) in zip(axs, scheds.items()):
    L = day_load(s)
    a.imshow(L, cmap="Reds", vmin=0, vmax=3, aspect="auto")
    for (i, j), v in np.ndenumerate(L):
        a.text(j, i, int(v), ha="center", va="center", fontsize=7)
    a.set_xticks(range(len(DAYS)), [d[5:] for d in DAYS], fontsize=6, rotation=45)
    a.set_yticks(range(4), [f"Y{y}" for y in range(1, 5)], fontsize=7)
    sc = validate(inst, s)["score"]
    a.set_title(f"{k}: same-day pairs = {sc['same_day_pairs']//100}", fontsize=8)
    tag = k.replace(" ", "")
    nums.append(f"\\newcommand{{\\{tag}sameday}}{{{sc['same_day_pairs']//100}}}")
    nums.append(f"\\newcommand{{\\{tag}Pnorm}}{{{sc['P_norm']:.2f}}}")
fig.tight_layout(); fig.savefig(OUT / "day_load.pdf")
lines = [f"{inst.period_label(t)} & {e} & {inst.year[e]} & {', '.join(rs)} \\\\"
         for e, (t, rs) in sorted(best.items(), key=lambda kv: (kv[1][0], kv[0]))]
(OUT / "best_schedule_table.tex").write_text(
    "\\begin{tabular}{llcl}\\toprule\nperiod & exam & yr & rooms\\\\\\midrule\n"
    + "\n".join(lines) + "\n\\bottomrule\\end{tabular}\n", encoding="utf-8")
(OUT / "numbers_extra.tex").write_text("\n".join(nums) + "\n", encoding="utf-8")
print("part 1 done")
