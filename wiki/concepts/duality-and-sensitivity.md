---
title: LP Duality, Shadow Prices & Sensitivity Analysis
category: concept
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf
updated: 2026-12-10
tags: [duality, shadow-prices, complementary-slackness, sensitivity, pulp, interior-point]
---

# LP Duality, Shadow Prices & Sensitivity Analysis

> Source: `docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf` (Slides 1–19)

## 1. Primal–Dual Pair (Production $\rightleftarrows$ Pricing)
| Primal (Producer) | Dual (Resource Pricer) |
|---|---|
| $\max z = c^\top x$ | $\min w = b^\top y$ |
| s.t. $Ax \le b, \; x \ge 0$ | s.t. $A^\top y \ge c, \; y \ge 0$ |
| One variable per product ($x_j$) | One price per resource constraint ($y_i$) |

**Recipe:** constraints $\rightleftarrows$ variables, $b \rightleftarrows c$, $\max/\le \rightleftarrows \min/\ge$, $A \to A^\top$.

## 2. Fundamental Duality Theorems
- **Weak Duality:** For every primal-feasible $x$ and dual-feasible $y$:
  $$c^\top x \le (A^\top y)^\top x = y^\top (Ax) \le b^\top y$$
  Any dual-feasible $y$ certifies an upper bound on primal profit; if $c^\top x = b^\top y$, both are provably optimal.
- **Strong Duality:** If an LP has an optimal solution, so does its dual and $z^* = w^*$ (zero duality gap). Simplex produces $y^*$ for free in the final $z_j$ row over the slack columns.
- **Complementary Slackness (Slide 9):** At optimality, $y_i \cdot s_i = 0$ for every resource $i$ (and $x_j \cdot ((A^\top y)_j - c_j) = 0$ for every product $j$).
  - Spare capacity ($s_i > 0$) $\Rightarrow$ shadow price $y_i = 0$.
  - Positive price ($y_i > 0$) $\Rightarrow$ resource is fully utilized ($s_i = 0$).
- **Primal–Dual Outcome Matrix (Slide 10):**
  - Primal optimal $\Leftrightarrow$ Dual optimal ($z^* = w^*$).
  - Primal unbounded $\Rightarrow$ Dual infeasible (useful debugging signal!).
  - Primal infeasible $\Rightarrow$ Dual unbounded or infeasible.

## 3. Shadow Prices & Sensitivity Ranging
- **Shadow price $y_i$:** Marginal increase in $z^*$ per unit increase in RHS $b_i$, valid **only within the current optimal basis range**.
  - Job-Mix example: Memory $y_2 = 1.5$ holds for $b_2 \in [6, 18]$; below $6$ price jumps to $2.5$, above $18$ price drops to $0$.
- **Objective Ranging:** Plan $(2,6)$ stays optimal as long as $c$ remains inside the vertex's normal cone (e.g., $c_1 \in [0, 7.5]$ at $c_2=5$).
- **Four Critical Pitfalls (Slide 14):**
  1. **Degeneracy can make basis-specific ranges collapse and dual prices non-unique.** These are possible effects, not necessary consequences for every degenerate LP; check the actual problem.
  2. **Marginal $\ne$ total** (do not multiply $y_i \cdot b_i$ past a kink).
  3. **One-at-a-time only** (joint changes require re-solving).
  4. **Integer models break shadow prices:** Duals belong to the **LP relaxation**; after Branch-and-Bound (Week 12), ILP shadow prices are not well-defined! *(Crucial for critical evaluation in our [Exam Timetabling Project](../project/exam-timetabling-project.md)!)*

## 4. Simplex vs. Interior-Point Methods & Tooling
- **Simplex:** Walks boundary vertices; warm-startable; exact vertex solutions; exponential worst-case, fast in practice.
- **Interior-Point (Barrier, Karmarkar 1984):** Cuts through the interior along the central path; polynomial worst-case; excels on huge sparse LPs; primal-dual by construction.
- **Tool roles:** PuLP and OR-Tools provide modeling interfaces; the selected backend determines the algorithm. Solver-specific simplex/barrier, parallel portfolio and crossover features should be checked in that backend's documentation rather than assumed for every tool. [Week 04, Slide 16](../../docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf) distinguishes modeling layers from solvers.
- **PuLP Workflow (Slide 16):** Name constraints (`m += 2*x2 <= 12, "memory"`) and read `(c.pi, c.slack)` directly after `m.solve(pl.PULP_CBC_CMD(msg=0))`.
- **CE Case — Data-Center Pod Sizing (Slide 17):** Duals reveal GPU stock has $y = 0$ (unused capacity) while cooling is worth $5\text{ k₺/day/kW}$ (2× power) $\Rightarrow$ *buy chillers, not GPUs*.

## Cross-Links
- [Integer Programming & Bounds](integer-programming-and-bounds.md)
- [Experiment Protocol](../project/experimental-protocol.md) *(discrete room/day sensitivity)*
- [Linear Programming & Simplex](linear-programming-and-simplex.md)
- [Labs Summary & Code Patterns](../labs-and-exam/labs-summary.md)
- [Exam Timetabling Project Blueprint](../project/exam-timetabling-project.md)
