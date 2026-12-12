"""Cohort lower bounds vs. fairness-SA results -> paper/figures/numbers_bound.tex."""
from pathlib import Path

import pandas as pd

from examopt.data import build_instance
from examopt.fair import cohort_lower_bound

ROOT = Path(__file__).resolve().parent
OUT = ROOT.parent / "paper" / "figures"
inst = build_instance(0.0)
lb = {y: cohort_lower_bound(sum(inst.year[e] == y for e in inst.exams), inst.n_periods) for y in (1, 2, 3, 4)}
df = pd.read_csv(ROOT / "results" / "fair.csv")
hit = {lam: int((g.maxPy / 100 <= max(lb.values()) + 1e-9).sum()) for lam, g in df.groupby("lam")}
print("LB per cohort:", lb, "seeds at bound:", hit)
(OUT / "numbers_bound.tex").write_text(
    f"\\newcommand{{\\LBfour}}{{{lb[4]}}}\n"
    f"\\newcommand{{\\LBone}}{{{lb[1]}}}\n\\newcommand{{\\LBthree}}{{{lb[3]}}}\n"
    f"\\newcommand{{\\HitBase}}{{{hit[0]}}}\n\\newcommand{{\\HitFair}}{{{hit[16]}}}\n", encoding="utf-8")
