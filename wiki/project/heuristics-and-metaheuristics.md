---
title: Heuristics, Metaheuristics & Matheuristics for Exam Timetabling
category: project
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf (Weeks 12, 14)
  - docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf (Slide 15)
  - Web research 2026-12-10 (see references.md)
updated: 2026-12-10
tags: [dsatur, kempe-chain, simulated-annealing, lahc, great-deluge, abc, genetic-algorithm, lns, matheuristic, delta-evaluation]
---

# Heuristics, Metaheuristics & Matheuristics

> **Rol:** İngilizce teknik referans. Projede kullanılacak ana yöntemler (Greedy, MILP, Greedy+SA) ve validator [Algoritmalar ve Doğrulama](algorithms-and-validation.md) sayfasında kanoniktir.
> Bu sayfa şunları ekler:
> - sıralama kuralları tablosu,
> - Kempe zinciri ispatı,
> - ITC-2007 için ayarlanmış SA parametreleri,
> - LAHC / Great Deluge,
> - GA / ABC / PSO'nun literatürdeki gücü,
> - MILP-LNS matheuristic ayrıntısı.
>
> Week 1, Slide 15 maps "Intractable / very large" problems to metaheuristics (Week 14). This page supports **Section IV (Method)**.

## 1. Constructive heuristics (the baseline and the initial solution)
**Model:** exams are vertices, periods are colours, and a clash-free timetable is a proper colouring with at most $\lvert T\rvert$ colours (Carter, Laporte & Lee 1996). Exams are placed one at a time, **hardest first**:

| Rule | Priority | Type |
|---|---|---|
| Largest Degree (LD) | number of conflicting exams | static |
| Largest Weighted Degree (LWD) | $\sum_j w_{ij}$ | static |
| Largest Enrollment (LE) | $n_e$ | static |
| Colour Degree (CD) | number of already-scheduled neighbours | dynamic |
| **Saturation Degree (SD / DSATUR**, Brélaz 1979) | fewest feasible periods left | dynamic, **usually the best single rule** |

- **Tie-breaking:** SD → LD → LWD.
- **Backtracking:** when an exam has no feasible period, unschedule the cheapest conflicting exams and put them back in the queue (Carter). Müller's *Iterative Forward Search* is the advanced version.
- **Room assignment after the period is chosen:** **Best-Fit Decreasing**. Sort the period's exams by size, largest first, and give each the smallest room that fits, so big halls stay free. Alternatively solve a small exact GAP per period.

## 2. Neighbourhood moves
| Move | Description | Keeps clash-feasibility? | Affects |
|---|---|---|---|
| Move | exam $e$ to a new period (and/or room) | ❌ (penalise with $w_H$) | everything |
| Swap | exchange the periods of two exams | ❌ | everything |
| **Kempe chain** | swap a connected component between two periods | ✅ | proximity, rooms |
| Period swap | exchange **all** exams of periods $p$ and $q$ | ✅ (rooms too) | proximity only, very cheap |
| Room move/swap | change room only | ✅ | capacity, room penalties |

### Kempe chain, worked example (Thompson & Dowsland)
- Period $p=\{A,B,C\}$, period $q=\{D,E\}$. Conflict edges: A–D, D–B, C–E.
- Start from A with target $q$. A conflicts with D, and D conflicts with B, so the chain is $K=\{A,B,D\}$.
- After the swap: $p=\{C,D\}$, $q=\{A,B,E\}$, with **no clash**.
- **Why it never creates a clash.** Exams within one period never conflicted with each other. Every $p$–$q$ conflict edge has both ends inside the same component, so both ends move together. Exams outside $K$ have no edge into $K$, otherwise they would belong to it.
- ⚠ Room capacity can still break. Re-run the per-period room assignment, or reject the move.

### Delta evaluation (≈100× speed-up)
Moving exam $e$ from $p$ to $q$ changes the Carter cost by:
$$\Delta=\sum_{j\in N(e)} w_{ej}\,[\,\omega(\lvert q-t_j\rvert)-\omega(\lvert p-t_j\rvert)\,],\qquad \omega(d)=2^{5-d}\ (d\le5)$$
- Cost is $O(\deg e)$, not $O(\lvert E\rvert^2)$.
- For a Kempe chain, sum over $K$. Pairs inside $K$ keep their distance $\lvert p-q\rvert$, so they cancel.
- **Implementation:** NumPy arrays plus adjacency lists (optionally Numba). Per-period seat-usage arrays give $O(1)$ capacity checks.
- **TDD test:** the delta must equal full-recompute(after) − full-recompute(before) on random moves.

## 3. Single-solution metaheuristics
### Simulated Annealing (main metaheuristic)
- Accept a worsening move with probability $e^{-\Delta/T}$.
- **Start temperature:** sample about 1000 random moves and set $T_0=-\overline{\Delta^+}/\ln\chi_0$ with $\chi_0\approx0.8$.
- **Geometric cooling:** $T\leftarrow\alpha T$.
- **Reheating:** after $K$ levels without improvement, set $T\leftarrow0.3T_0$.
- **Stop:** on a **wall-clock budget**, so the comparison is fair.
- Hard constraints are *penalised* with weight $w_H$ rather than forbidden.

**Tuned values from the ITC-2007 study** (Battistutta, Schaerf & Urli 2017, F-Race):

| $T_0$ | $T_0/T_{\min}$ | $\alpha$ | accepted/sampled $\rho$ | $w_H$ |
|---|---|---|---|---|
| 700 (400–1000) | ≈1390 | 0.99 | 0.14 | 21 |

- Cooling triggers after $n_S$ samples **or** $n_A$ acceptances, which shortens the useless hot phase.
- **Finding:** per-instance parameters predicted from features beat one global setting.

### Cheap, strong alternatives
| Method | Rule | Parameters | Evidence |
|---|---|---|---|
| **Late Acceptance HC** (Burke & Bykov) | accept if cost ≤ cost from $L$ iterations ago | only $L$ (≈500–5000) | matched or beat SA on Toronto; **about 20 lines of code** |
| Great Deluge (Burke et al. 2004) | accept if cost ≤ level $B$; $B$ falls linearly | target and time | very competitive on Toronto |
| Tabu Search (Di Gaspero & Schaerf 2001) | best non-tabu neighbour | tenure, candidate size | good but slow (full scans) |

## 4. Population methods (Week 14 requirement)
| Method | Representation | Known result |
|---|---|---|
| GA | period vector (needs repair), or **permutation + SD decoder** (always feasible) | **pure GA is weak**; memetic GA (GA + local search) works |
| **ABC** (Alzaqebah & Abdullah 2014/2015) | food source = timetable; bees apply move/swap/Kempe | plain ABC is weak; **ABC + LAHC** is competitive on Toronto & ITC-2007 |
| Discrete PSO | velocity = swap sequence | converges too early; weak alone |
| Hyper-heuristics | choose which low-level move to apply | strong with a good acceptance rule |

**Literature ranking:**
- **Strong:** multi-neighbourhood SA, LAHC/GD, hybrid ABC, matheuristics.
- **Medium:** tabu, memetic GA.
- **Weak:** pure GA, pure PSO.

This is useful as a *critical* point in the paper: if you include GA/PSO for the course, expect them to lose and explain why.

## 5. Matheuristic: MILP-based Large Neighbourhood Search (bridges Week 12 and Week 14)
```text
incumbent ← DSATUR + SA
repeat until time budget:
    S ← destroy(incumbent)          # 2–3 consecutive days | worst-penalty exams + neighbours | one cohort
    fix x[e,·] for e ∉ S to incumbent values
    solve restricted MILP over S (HiGHS/CP-SAT, 5–30 s, incumbent as MIP start ⇒ never worse)
    accept if better; adapt |S| (grow if solved fast, shrink if it timed out)
```
**Why it is a strong contribution:**
- Small subproblems have tight LPs and little symmetry, so Branch-and-Bound proves them optimal quickly even when the full model stalls.
- New side constraints are just extra linear rows. No new move operators are needed.
- The paper can report UB (LNS), LB (full MILP) and the **gap closed**.
- **Engineering tip:** build the model once and change only variable bounds to fix or free variables. This keeps Python overhead low.

Variants:
- **Relax-and-fix:** day-by-day windows, with the later windows relaxed to LP.
- **Warm-starting** the full MILP from the SA solution.

## Cross-Links
- [Formulation Deep-Dive](formulation-deep-dive.md)
- [Experiment Methodology](experiment-methodology.md)
- [Research Ideas & Contribution Options](research-ideas.md)
- [Unconstrained Optimization](../concepts/unconstrained-optimization.md) (local vs. global search intuition)
- [References](references.md)
