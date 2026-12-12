---
title: Experiment Methodology & Reproducibility
category: project
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf (project deliverables)
  - Web research 2026-12-10 (Derrac et al. 2011; Dolan & Moré 2002; Aiex et al. 2002)
updated: 2026-12-10
tags: [experiments, statistics, wilcoxon, friedman, performance-profiles, ttt-plots, reproducibility, tdd]
---

# Experiment Methodology & Reproducibility

> **Rol:** İngilizce teknik referans. Bütçe, seed ve fizibilite kuralları [Deney Protokolü](experimental-protocol.md) sayfasında, teslim kaydı [Makale ve Teslim Planı](paper-and-delivery-plan.md) sayfasında kanoniktir.
> Bu sayfa şunları ekler:
> - istatistik testleri (Wilcoxon, Friedman + Holm, $A_{12}$),
> - performans profilleri ve TTT grafikleri,
> - repo iskeleti,
> - TDD ile önce yazılacak testler.
>
> This supports **Section V** and **Section VI**. Every number in the paper must come from a script (project requirement: code producing every result).

## 1. Fair comparison protocol
- **Same machine, same wall-clock budget, one thread for every method.** Example budgets: 60 s and 300 s.
  - For population methods, *also* report the number of objective evaluations.
  - If CP-SAT runs with 8 workers, report that separately as "parallel CP-SAT", not as the main comparison.
- **Stochastic methods** (SA, LAHC, ABC, GA): run **≥ 10 seeds (30 is better)** per instance. Report best / mean / median / std / feasibility rate.
- **Exact methods:** report UB, LB, gap (the uniform formula in [solvers-and-tooling.md](solvers-and-tooling.md)), time to optimality or "TL", and node count.
- **Report the hardware and versions:** CPU, RAM, OS, Python, and the HiGHS / OR-Tools versions.
- **Parameter tuning:** tune on *separate* training instances (grid search or irace) and report how much tuning each method got. Untuned baselines make a comparison unfair.

## 2. Statistics (Derrac, García, Molina & Herrera 2011)
| Question | Test | Python |
|---|---|---|
| Is A better than B on one instance? | Mann–Whitney U on the per-seed results | `scipy.stats.mannwhitneyu` |
| Is A better than B across instances? | Wilcoxon signed-rank on per-instance means | `scipy.stats.wilcoxon` |
| Ranking of ≥ 3 algorithms | Friedman test + Holm/Nemenyi post-hoc, with a critical-difference diagram | `scipy.stats.friedmanchisquare`, `scikit-posthocs` |
| How big is the difference? | Vargha–Delaney $A_{12}$ effect size | about 5 lines of code |

## 3. Figures that make the paper strong
1. **Convergence curves:** best-so-far cost vs. time, showing the median and the IQR band over seeds. Overlay the MILP incumbent and its bound so the gap is visible.
2. **Scalability plot:** instance size (S/M/L/XL) vs. time and gap. Expect MILP time to blow up and SA time to grow roughly linearly.
3. **Performance profile** (Dolan & Moré 2002): $\rho_s(\tau)$ = fraction of instances where method $s$ is within a factor $\tau$ of the best.
4. **Time-to-target plot** (Aiex, Resende & Ribeiro 2002): sort the hit times, then plot $p_i=(i-0.5)/n$.
5. **LP-bound table:** pairwise vs. clique vs. window formulations (see [formulation-deep-dive.md §4](formulation-deep-dive.md)).
6. **Sensitivity curves:** objective vs. number of days and vs. number of rooms (re-solve sensitivity).
7. **The timetable itself:** a heat-map of Room × (Day, Slot). It is also a graphical-abstract panel.

## 4. Reproducibility checklist (GitHub repo)
```text
exam-timetabling/
├── README.md               # one command reproduces every table and figure
├── requirements.txt        # pinned versions
├── configs/*.yaml          # one file per experiment (instances, budgets, seeds)
├── data/                   # downloaded benchmarks + generated instances (seeded)
├── src/etp/
│   ├── instance.py         # parsers (Toronto, ITC-2007, JSON) → one Instance class
│   ├── generator.py        # seeded synthetic generator
│   ├── validator.py        # independent feasibility + cost checker (the test oracle)
│   ├── construct.py        # DSATUR + room best-fit
│   ├── milp.py             # HiGHS / PuLP model(s)
│   ├── cpsat.py            # CP-SAT model
│   ├── sa.py, lahc.py      # metaheuristics with delta evaluation
│   └── lns.py              # MILP-LNS matheuristic
├── experiments/run.py      # writes results/*.csv (one row per run)
├── analysis/*.py           # statistics + figures → paper/figures/
├── tests/                  # pytest (written FIRST, per TDD)
└── paper/                  # IEEE LaTeX (IEEEtran) + graphical abstract
```
**Rules:**
- Pass `numpy.random.default_rng(seed)` explicitly everywhere.
- Store raw results in CSV and generate figures only from the CSVs.
- **Every solver's output must pass `validator.py`.** The validator never shares code with the solvers.

## 5. Tests to write first (TDD per AGENTS.md §4)
1. `validator` correctly detects a clash, a capacity overflow, and an unscheduled exam (hand-made tiny instances).
2. The Carter cost on a hand-computed 4-exam example matches an exact value.
3. **Delta evaluation = full recompute** on 1000 random moves.
4. **The Kempe move never creates a clash** (property test).
5. MILP optimum on a tiny instance (≤ 8 exams) = brute-force optimum.
6. **LP relaxation ≤ MILP optimum ≤ any heuristic value** (the bound sandwich from Week 4's weak duality, applied to ILP).
7. The generator gives identical output for the same seed.

## Cross-Links
- [Benchmarks & Datasets](benchmarks-and-datasets.md)
- [Solvers & Tooling](solvers-and-tooling.md)
- [Heuristics & Metaheuristics](heuristics-and-metaheuristics.md)
- [Project Blueprint](exam-timetabling-project.md)
