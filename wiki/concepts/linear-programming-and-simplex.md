---
title: Linear Programming & the Simplex Method
category: concept
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_03.pdf
updated: 2026-12-10
tags: [linear-programming, simplex, tableau, polyhedron, bfs, blands-rule]
---

# Linear Programming & the Simplex Method

> Source: `docs/27G_CSE413_5013_Optimization_Theory_Week_03.pdf` (Slides 1–26)

## 1. Forms & Geometry
- **Inequality form (modeling/geometry):** $\max c^\top x \;\text{s.t.}\; Ax \le b, \; x \ge 0$.
- **Standard form (algebra/tableau):** $\max c^\top x \;\text{s.t.}\; Ax = b, \; x \ge 0$ (add nonnegative **slack** variables $s_i \ge 0$ for $\le$ constraints; convert $\min \leftrightarrow \max$ by negating $c$; free $x = x^+ - x^-$).
- **Polyhedron:** Intersection of half-spaces $Ax \le b$ is a convex polyhedron (a *polytope* if bounded).
- **Basic Feasible Solution (BFS):** Intersecting $n$ constraint boundaries gives a basic solution; feasible ones are the **vertices** (extreme points). Brute-force enumeration is impossible: $\binom{n+m}{n}$ grows astronomically ($\sim 10^{29}$ for $n=m=50$).
- **Fundamental Theorem of LP (Slide 9):** For a feasible standard-form LP with finite attained optimum, some BFS is optimal. More generally, the optimal-vertex statement requires the feasible polyhedron to have an extreme point; arbitrary LP feasible sets can contain lines and have no vertices.
- **Four Possible Outcomes:** Unique optimal vertex, alternative optima (optimal face/edge), infeasible, or unbounded (`scipy.optimize.linprog` status 0 / 2 / 3).

## 2. Running Example: Job-Mix LP (Slides 4, 14–19)
$$\max z = 3x_1 + 5x_2 \quad \text{s.t.} \quad x_1 \le 4\;(\text{accel}), \quad 2x_2 \le 12\;(\text{mem}), \quad 3x_1 + 2x_2 \le 18\;(\text{CPU}), \quad x_1,x_2 \ge 0$$
- **Simplex Walk:** $(0,0) \xrightarrow{z: 0 \to 30} (0,6) \xrightarrow{z: 30 \to 36} (2,6)$.
- **Final Solution:** $x_1^* = 2, x_2^* = 6, s_1^* = 2$ (idle accelerator), $s_2^* = s_3^* = 0$ (binding memory & CPU), $z^* = 36$.
- **Hidden Dual (Slide 19):** Final $z_j$ under slack columns $(s_1, s_2, s_3)$ are $(0, 3/2, 1)$ — the **shadow prices** explained in [Duality & Sensitivity Analysis](duality-and-sensitivity.md).

## 3. Tableau Simplex Algorithm (Price $\rightarrow$ Ratio Test $\rightarrow$ Pivot)
1. **Initialize BFS:** For the displayed $\le$ form with $b\ge0$, put slack variables in the basis ($x=0,s=b$). Otherwise an initial feasible basis must be found, for example by Phase I; slack variables alone do not guarantee feasibility.
2. **Pricing (Entering Variable):** Compute $z_j = \sum c_B a_{ij}$ and **reduced costs** $c_j - z_j$.
   - **Optimality Test (max):** At a feasible tableau, if $c_j-z_j\le0$ for all $j$, stop: reduced costs certify optimality. Zero reduced cost on a nonbasic variable suggests a possible alternative optimum; under degeneracy a pivot can have zero length, so a distinct optimal point is not automatic.
   - Otherwise, pick entering column $j$ with largest positive $c_j - z_j$ (Dantzig's rule).
3. **Minimum-Ratio Test (Leaving Variable):** Among rows with $a_{ij} > 0$, choose row $i$ minimizing $b_i / a_{ij}$ (first basic variable to hit $0$). If no $a_{ij} > 0$, the LP is **unbounded**.
4. **Pivot:** Scale pivot row so $a_{ij}=1$, eliminate column $j$ from all other rows, update basis and repeat.

### Geometry $\rightleftarrows$ Algebra Dictionary (Slide 25)
| Concept | Geometry | Algebra (Tableau) |
|---|---|---|
| Feasible region | Polyhedron $\{x: Ax \le b, x \ge 0\}$ | Tableau rows (with slacks) |
| Corner / vertex | Extreme point | Basic feasible solution (basis) |
| Move to neighbor | Walk one edge | One pivot (entering $\rightleftarrows$ leaving) |
| Improving direction | Edge points uphill | Positive reduced cost $c_j - z_j > 0$ |
| Optimality | No uphill edge | All $c_j - z_j \le 0$ (certificate) |

## 4. Degeneracy, Cycling & Complexity
- **Degenerate BFS:** A basic variable equals $0$ (more than $n$ boundaries meet at a vertex) $\Rightarrow$ pivots may move zero distance (stalling) or repeat forever (**cycling**).
- **Bland's Rule (Slide 21):** Always pick the **smallest-index** entering and leaving candidates $\Rightarrow$ guarantees finite termination (no cycling).
- **Complexity (Slide 22):**
  - *Worst-case:* Exponential — **Klee–Minty cube** visits $2^n - 1$ vertices under Dantzig's rule.
  - *Practice:* The slides describe favorable empirical pivot counts; this is not a universal $O(m)$ complexity guarantee. Smoothed analysis (Spielman & Teng, 2004) studies performance under perturbations with explicit model assumptions.

## 5. CE Application: Bandwidth Allocation LP (Slide 23)
Maximize $f_1 + f_2 + f_3$ over 3 SRC$\to$DST paths sharing 5 capacitated links $\Rightarrow f^* = (7, 8, 1)$ (16 Gbps). Shared links couple paths, making greedy allocation suboptimal.

## Cross-Links
- [Integer Programming & Bounds](integer-programming-and-bounds.md)
- [Duality & Sensitivity Analysis](duality-and-sensitivity.md)
- [Midterm Preparation Notes](../labs-and-exam/midterm-prep.md) *(High-priority exam topic)*
- [Exam Timetabling Project Blueprint](../project/exam-timetabling-project.md) *(LP relaxations power MILP Branch-and-Bound)*
