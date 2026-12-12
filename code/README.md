# Exam Room–Date–Time-Slot Optimization (CSE 413/5013 term project)

Akdeniz CSE Fall 2026 final exams: 30 exams, 12 rooms, 36 periods.
Methods: DSATUR greedy, simulated annealing with exact room DP, warm-started MILP (HiGHS).

## Setup
```
pip install numpy scipy pandas highspy matplotlib openpyxl pytest
```
Tested with Python 3.13.3, SciPy 1.15.3, highspy (HiGHS 1.x), Windows 11, AMD Ryzen 5 5600H.

## Reproduce everything in the paper
```
cd code
python -m pytest -q                  # 14 tests (validator, rooms, greedy, SA, MILP, LP bound)
python run_experiments.py            # full experiments -> results/ (about 25 min, 1 thread)
python make_paper_assets.py          # figures + tables -> ../paper/figures/
python make_graphical_abstract.py    # -> ../graphical-abstract/
cd ../paper && pdflatex paper.tex && pdflatex paper.tex
```
`python run_experiments.py --quick` gives a 2-minute smoke run in `results_quick/`; it is not the paper result.

## Layout
- `examopt/data.py` instance (rooms, courses, conflict rules, seeded retake generator), draft parser
- `examopt/validator.py` independent hard-constraint check and scores (P, W, M)
- `examopt/rooms.py` exact per-period room assignment (DP over room types)
- `examopt/greedy.py`, `examopt/sa.py`, `examopt/milp.py` methods
- Raw draft: `../docs/CSE-TR (1).xlsx` (read only)

## Assumptions
n_e = 100 for every exam; effective exam capacity 45 (40 for amphitheatres); conflicts = same year or both elective; retakes are synthetic (rho in {0, 5, 10, 20}%).

AI assistance was used for code and text; see the declaration in the paper.
