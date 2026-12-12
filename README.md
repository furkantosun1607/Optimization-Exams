# Exam Room–Date–Time-Slot Optimization

**CSE 413 / 5013 Optimization Theory and Applications — Term Project**  
**Author:** Furkan Tosun · Department of Computer Engineering, Akdeniz University, Antalya, Turkey  
**Repository:** https://github.com/furkantosun1607/Optimization-Exams

---

## Overview

This repository contains the complete, reproducible implementation, IEEE research paper, graphical abstract, and course knowledge wiki for **University Examination Timetabling with Multi-Room Splitting and Lab-Only Constraints**, modeled on the Fall 2026–2027 final exam schedule of the Akdeniz University Computer Engineering department.

### Problem Summary
- **30 exams** across 4 cohorts (18 mandatory, 12 electives; 8 lab-only exams).
- **12 rooms** with **effective exam seating capacities** (anti-cheating layout): `45` seats for classrooms/labs (10 rooms) and `40` seats for amphitheatres (`Amfi3`, `Amfi4`) — **530 seats/period** total.
- **36 disjoint 60-minute periods** across 9 working days (4 slots/day, including the Friday 14:30 shift).
- **Curricular conflict graph:** Same-year cliques + 12-elective clique → **139 edges** (density `0.320`, clique number $\omega(G)=12$). Adjacent-year retake students are generated deterministically via seeded sampling at rates $\rho \in \{0, 5, 10, 20\}\%$ (16 benchmark instances total).

### Methods Compared
1. **Constructive Baseline (`examopt/greedy.py`):** DSATUR-style graph coloring coupled with exact per-period room assignment.
2. **Exact Per-Period Room Oracle (`examopt/rooms.py`):** Dynamic programming over room types enforcing multi-room splitting and lab-only eligibility.
3. **Simulated Annealing (`examopt/sa.py` & `examopt/fair.py`):** Move + swap neighborhoods over feasible timetables with exact room DP, plus a **minimax fairness** variant bounding the worst-off cohort.
4. **Warm-Started MILP (`examopt/milp.py`):** HiGHS (`highspy`) binary formulation with aggregated room rows, outer no-good cuts, and separate LP-relaxation bound computation.
5. **Independent Validator (`examopt/validator.py`):** Standalone oracle re-checking every hard constraint and recomputing Carter proximity $P/|U|$, same-day pairs, empty seats $W$, and room uses $M$.

### Key Findings
- Every Greedy, SA, and MILP run produced a **100% validated feasible** timetable and eliminated the real elective-pool clash (`CSE 341` / `CSE 409`) present in the departmental draft.
- **SA** achieved the lowest penalty across all $\rho$, reducing the greedy penalty by **24.9%** at $\rho=0$ in under 1 second.
- **MILP** improved its warm start only at $\rho=0$ and stayed behind SA across all instances; both its LP relaxation and dual bound remained **0.0** (a structural consequence of proximity linearizations, proved in Proposition 2 of the paper).
- **Minimax SA** reached the combinatorial cohort lower bound (Proposition 3) on every seed for $\lambda \ge 16$, making the *price of fairness* explicit.

---

## Deliverables & Repository Layout

```text
Optimization-Exams/
├── paper/
│   ├── paper.pdf                  # Compiled 8-page IEEE conference paper
│   ├── paper.tex                  # Main LaTeX source (IEEEtran)
│   ├── sec_*.tex, refs.tex        # Paper sections & verified bibliography
│   └── figures/                   # Auto-generated PDF plots & LaTeX tables
├── graphical-abstract/
│   ├── graphical_abstract.png     # High-resolution graphical abstract (PNG)
│   └── graphical_abstract.pdf     # Vector graphical abstract (PDF)
├── code/
│   ├── examopt/                   # Core Python package (data, rooms, validator, greedy, sa, milp, fair)
│   ├── tests/                     # Unit & property tests (pytest)
│   ├── run_experiments.py         # Main benchmark runner (16 instances × Greedy/SA/MILP)
│   ├── run_extra.py               # SA sensitivity/ablation & extended MILP time-limit runs
│   ├── run_fair.py                # Minimax cohort fairness experiments
│   ├── make_paper_assets.py       # Generates paper/figures/* tables and plots
│   ├── make_extra_assets.py       # Generates sensitivity & MILP scaling figures
│   ├── make_extra_assets_sa.py    # Generates SA ablation assets
│   ├── make_fairness.py           # Generates fairness trade-off assets
│   ├── make_minimax_bound.py      # Verifies Proposition 3 cohort lower bound
│   ├── make_data_appendix.py      # Generates appendix exam/room tables
│   ├── make_graphical_abstract.py # Generates graphical-abstract/*.{png,pdf}
│   └── results/                   # Raw CSV/JSON outputs from paper runs
├── docs/                          # Read-only raw institutional draft (CSE-TR (1).xlsx)
├── wiki/                          # Karpathy-style LLM wiki (course concepts, formulation, literature)
├── index.md                       # Master wiki catalog
├── log.md                         # Chronological wiki audit trail
└── AGENTS.md                      # Wiki schema & engineering rules
```

---

## Setup & Reproduction

### 1. Environment
Tested on **Windows 11**, **Python 3.13.3**, AMD Ryzen 5 5600H (14 GB RAM), single-threaded.

```bash
pip install numpy scipy pandas highspy matplotlib openpyxl pytest
```

### 2. Run Automated Tests
```bash
cd code
python -m pytest -q
```

### 3. Reproduce All Paper Results, Figures & Graphical Abstract
```bash
cd code
python run_experiments.py            # Main experiments -> results/ (~25 min, 1 thread)
python run_extra.py                  # SA sensitivity & extended MILP runs -> results/
python run_fair.py                   # Minimax fairness runs -> results/
python make_paper_assets.py          # Main tables & figures -> ../paper/figures/
python make_extra_assets.py          # Extra figures -> ../paper/figures/
python make_extra_assets_sa.py       # SA sensitivity assets -> ../paper/figures/
python make_fairness.py              # Fairness assets -> ../paper/figures/
python make_minimax_bound.py         # Minimax bound macros -> ../paper/figures/
python make_data_appendix.py         # Appendix tables -> ../paper/figures/
python make_graphical_abstract.py    # Graphical abstract -> ../graphical-abstract/
```
> **Quick smoke test (~2 min):** `python run_experiments.py --quick` writes to `code/results_quick/` without overwriting `code/results/`.

### 4. Compile the IEEE Paper (LaTeX)
```bash
cd paper
pdflatex paper.tex
pdflatex paper.tex
```

---

## Explicit Modeling Assumptions
- Uniform exam enrolment $n_e = 100$ and duration $d_e = 60\text{ min}$ (changeable in `code/examopt/data.py`).
- Effective exam capacities: `45` for classrooms/labs, `40` for amphitheatres.
- Curricular conflict rules (same cohort or shared elective pool) + synthetic seeded adjacent-year retakes ($\rho \in \{0, 5, 10, 20\}\%$).
- Invigilator/proctor assignment is outside the current scope.

---

## AI Use Declaration
In accordance with the CSE 413 course policy, AI coding and writing assistants (Google Antigravity with Gemini and Claude models) were used to assist with literature synthesis, wiki organization, Python module/test scaffolding, and LaTeX editing. All modeling decisions and institutional assumptions were specified by the author, every quantitative result was generated deterministically by the submitted code and verified by the independent validator, and the author takes full responsibility for all code, results, and text.
