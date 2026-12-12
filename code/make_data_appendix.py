"""Data appendix, P decomposition and wall-clock rest metric (rho = 0).

    python make_data_appendix.py -> paper/figures/{exams_table, rooms_table, decomp_table,
                                    walltime_table}.tex, numbers_data.tex
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

import pandas as pd

from examopt.data import DAYS, LABS, SLOTS, SLOTS_FRI, build_instance, carter_h, load_draft
from examopt.fair import cohort_decomposition
from examopt.greedy import greedy
from examopt.rooms import RoomOracle

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"; OUT = ROOT.parent / "paper" / "figures"
DRAFT = ROOT.parent / "docs" / "CSE-TR (1).xlsx"
DUR = dt.timedelta(minutes=60)
inst = build_instance(0.0)
orc = RoomOracle(inst)
g = greedy(inst, orc)
best = {e: (v[0], v[1]) for e, v in json.load(open(RES / "best_schedule.json", encoding="utf-8")).items()}
scheds = {"Draft": load_draft(str(DRAFT)), "Greedy": g, "SA": best}


def start(t: int) -> dt.datetime:
    d = t // len(SLOTS)
    s = (SLOTS_FRI if d == 4 else SLOTS)[t % len(SLOTS)]
    return dt.datetime.fromisoformat(f"{DAYS[d]} {s}")


# --- exams per cohort / rooms -------------------------------------------------
rows = []
for y in (1, 2, 3, 4):
    comp = [e for e in inst.exams if inst.year[e] == y and not inst.elective[e]]
    elec = [e for e in inst.exams if inst.year[e] == y and inst.elective[e]]
    mark = lambda es: ", ".join(e + ("$^L$" if inst.lab_only[e] else "") for e in es) or "--"
    rows.append(f"{y} & {mark(comp)} & {mark(elec)} \\\\")
(OUT / "exams_table.tex").write_text(
    "\\begin{tabular}{cp{.42\\columnwidth}p{.42\\columnwidth}}\\toprule\nyr & compulsory & elective (pool)\\\\\\midrule\n"
    + "\n".join(rows) + "\n\\bottomrule\\end{tabular}\n", encoding="utf-8")
rr = [f"{r} & {c} & {'lab' if r in LABS else ('amphi' if c == 40 else 'class')} \\\\"
      for r, c in sorted(inst.rooms.items(), key=lambda x: (x[0] not in LABS, x[0]))]
(OUT / "rooms_table.tex").write_text(
    "\\begin{tabular}{lrl}\\toprule\nroom & $C_r$ & type\\\\\\midrule\n" + "\n".join(rr)
    + "\n\\bottomrule\\end{tabular}\n", encoding="utf-8")

# --- decomposition and wall-clock rest ------------------------------------------
drows, wrows, nums = [], [], []
for name, s in scheds.items():
    per = {e: s[e][0] for e in inst.exams}
    py, px = cohort_decomposition(inst, per)
    P = sum(py) + px
    drows.append(f"{name} & " + " & ".join(f"{p/100:.0f}" for p in py) + f" & {px/100:.0f} & {P/100:.0f} & {P/400:.2f} \\\\")
    lt1 = lt24 = far = wknd = 0
    for (i, j), k in inst.K.items():
        a, b = sorted((per[i], per[j]))
        if a == b:
            continue  # clash (draft only), counted by the validator
        rest = (start(b) - start(a) - DUR).total_seconds() / 3600
        hval = carter_h(b - a)
        lt1 += k * (rest < 1)
        lt24 += k * (rest < 24)
        far += k * hval * (rest >= 24)
        wknd += k * (b - a <= 2 and rest >= 48)
    share = 100 * far / P if P else 0.0
    wrows.append(f"{name} & {P/400:.2f} & {lt1} & {lt24} & {share:.0f} & {wknd} \\\\")
    nums.append(f"\\newcommand{{\\Far{name}}}{{{share:.0f}}}")
    nums.append(f"\\newcommand{{\\PX{name}}}{{{px/100:.0f}}}")
    print(name, "Py", py, "PX", px, "P", P, "lt1", lt1, "lt24", lt24, "far%", round(share, 1), "wknd", wknd)
(OUT / "decomp_table.tex").write_text(
    "\\begin{tabular}{lrrrrrrr}\\toprule\nsched. & $P_1$ & $P_2$ & $P_3$ & $P_4$ & $P_X$ & $P$ & $P/|U|$\\\\\\midrule\n"
    + "\n".join(drows) + "\n\\bottomrule\\end{tabular}\n", encoding="utf-8")
(OUT / "walltime_table.tex").write_text(
    "\\begin{tabular}{lrrrrr}\\toprule\nsched. & $P/|U|$ & $<$1\\,h & $<$24\\,h & \\% $P$ at $\\ge$24\\,h & wknd\\\\\\midrule\n"
    + "\n".join(wrows) + "\n\\bottomrule\\end{tabular}\n", encoding="utf-8")

runs = pd.read_csv(RES / "runs.csv")
m = runs[runs.method == "MILP"]
nums += [f"\\newcommand{{\\MilpCutsMax}}{{{int(m.cuts.max())}}}",
         f"\\newcommand{{\\MilpCutRuns}}{{{int((m.cuts > 0).sum())}}}",
         f"\\newcommand{{\\MilpRuns}}{{{len(m)}}}"]
(OUT / "numbers_data.tex").write_text("\n".join(nums) + "\n", encoding="utf-8")
print("MILP cuts:", m.cuts.tolist())
