---
title: Problem Formulation & Optimization Taxonomy
category: concept
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf
updated: 2026-12-10
tags: [formulation, standard-form, taxonomy, modeling, ilp, convexity]
---

# Problem Formulation & Optimization Taxonomy

> Source: `docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf` (Slides 1–21)

## 1. Standard Form & Three Ingredients
Every mathematical optimization problem is written in standard form:

$$\min_{x \in \mathbb{R}^n} f_0(x) \quad \text{s.t.} \quad f_i(x) \le 0 \;(i=1,\dots,m), \quad h_j(x) = 0 \;(j=1,\dots,p)$$

1. **Decision Variables ($x$):** Unknowns you control (continuous $\mathbb{R}$, integer $\mathbb{Z}$, or binary $\{0,1\}$). *Rule:* If you cannot change it, it is a **parameter (data)**, not a decision variable.
2. **Objective Function ($f_0(x)$):** Single quantifiable scalar measuring cost or utility. Maximizing $f$ is equivalent to minimizing $-f$. Multi-objective problems are handled via weighted sums or by turning secondary objectives into constraints ($\varepsilon$-constraint).
3. **Constraints ($f_i, h_j$) & Feasible Region:** Rules carving the feasible set out of $\mathbb{R}^n$. A constraint is **active (binding)** if it holds with equality at $x^*$. Outcomes:
   - **Feasible:** At least one $x$ satisfies all constraints.
   - **Infeasible:** Over-constrained (empty feasible set).
   - **Unbounded:** Objective improves indefinitely (missing constraint).

## 2. Local vs. Global Optima
- **Global minimum:** $f(x^*) \le f(x)$ for **all** feasible $x$.
- **Local minimum:** $f(x^*) \le f(x)$ only in a neighborhood of $x^*$.
- **Key bridge:** **Convexity** guarantees every local minimum is global (see [Calculus, Curvature & Convexity](calculus-curvature-and-convexity.md)).

## 3. Four Classification Axes (The Problem Landscape)
1. **Continuous vs. Discrete (Integer / Binary):** Real-valued knobs (derivatives exist) vs. combinatorial choices in $\mathbb{Z}$ or $\{0,1\}$ (no derivatives, often NP-hard; relax integers to reals for bounds).
2. **Linear vs. Nonlinear:** Linear $c^\top x, Ax \le b$ (optima at polytope vertices) vs. curved objectives/constraints.
3. **Convex vs. Non-convex (*The Great Watershed* — Rockafellar):** Single valley with provable optimality via duality vs. many local minima (NP-hard in general).
4. **Unconstrained vs. Constrained:** Stationary condition $\nabla f(x^*) = 0$ vs. boundary optima governed by Lagrange multipliers / KKT conditions.

## 4. Problem Class $\rightarrow$ Algorithm Mapping (Slide 15)
| Problem Class | Typical Method(s) | Course Week |
|---|---|---|
| Linear Program (LP) | Simplex, Interior-Point | 3–4 |
| Unconstrained Smooth | Gradient Descent, Newton / Quasi-Newton | 5–6 |
| Constrained Nonlinear | Lagrange / KKT, SQP | 7 |
| Convex | Interior-Point, CVXPY / DCP | 8–9 |
| Large-Scale / ML | SGD, Momentum, Adam, Proximal | 10–11 |
| **Integer / Combinatorial** | **Branch-and-Bound, Dynamic Programming** | **12–13** |
| **Intractable / Very Large** | **Heuristics, Metaheuristics (SA, GA, PSO, ABC)** | **14** |

## 5. Six-Step Modeling Recipe (Slide 17)
1. **Identify decision variables** (what you choose).
2. **Define the objective** (quantifiable min/max goal).
3. **List constraints** (physical limits, capacities, logical rules).
4. **Pin down variable types & fixed data** (continuous vs. binary/integer; parameters).
5. **Classify the problem** along the 4 axes.
6. **Choose a solver / algorithm** matching the class.

## 6. Modeling Clinic Examples
- **Circuit Energy Minimization (Slide 18):** $\min \sum C_i v_i^2$ s.t. $\text{delay}(v) \le T$, $v_{\min} \le v_i \le v_{\max}$. Class: continuous, nonlinear, convex (if delay modeled convexly), constrained.
- **Scheduler Throughput Maximization (Slide 19):** Assign $N$ tasks to $M$ processors:
  $$\max \sum_{i,j} x_{ij} \quad \text{s.t.} \quad \sum_j x_{ij} \le 1\;\forall i, \quad \sum_i w_i x_{ij} \le C_j\;\forall j, \quad x_{ij} \in \{0,1\}$$
  Class: **discrete (binary), linear, constrained $\rightarrow$ ILP** (NP-hard; solved by Branch-and-Bound or heuristics). *Directly analogous to our exam-to-room-slot assignment model!*

## Cross-Links
- [Calculus, Curvature & Convexity](calculus-curvature-and-convexity.md)
- [Linear Programming & Simplex](linear-programming-and-simplex.md)
- [Midterm Preparation Notes](../labs-and-exam/midterm-prep.md)
- [Exam Timetabling Project Blueprint](../project/exam-timetabling-project.md)
