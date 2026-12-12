---
title: Midterm Preparation Notes
category: exam
sources:
  - docs/midterm.docx
  - docs/theory.docx
  - docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf
  - docs/27G_CSE413_5013_Optimization_Theory_Week_03.pdf
updated: 2026-12-10
tags: [midterm, simplex, formulation, classification, exam-prep]
---

# Midterm Preparation Notes

> Synthesized from `docs/midterm.docx`, `docs/theory.docx`, and Weeks 1–6 slides.  
> **Format:** Week 8, covers Weeks 1–7, 30% of grade, **1 handwritten A4 formula sheet allowed**, no AI tools.

## 1. High-Probability Exam Questions (from `midterm.docx` & `theory.docx`)

### A. Tableau Simplex by Hand (`midterm.docx` + Week 3)
- Expect a **Week 3–style step-by-step Simplex tableau** question:
  1. Convert $\le$ constraints to standard form with slacks $s_i \ge 0$.
  2. Write initial tableau with $c_j$, $c_B$, $b$, $z_j$, and $c_j - z_j$.
  3. Select **entering variable** (largest positive $c_j - z_j$ for max; or smallest index under Bland's rule).
  4. Perform **minimum-ratio test** ($b_i / a_{ij}$ for $a_{ij} > 0$) to pick **leaving variable**.
  5. Pivot (normalize pivot row, eliminate entering column in other rows) and recompute $z_j$ and $c_j - z_j$.
  6. Stop when all $c_j - z_j \le 0$; read $x^*$, slacks $s^*$, objective $z^*$, and **shadow prices** ($z_j$ under slack columns).

### B. Six Steps of Problem Formulation (`theory.docx` Q1, 10 pts)
Be able to write concisely in English:
1. **Decision variables:** Identify what can be controlled or chosen.
2. **Objective:** Define what should be minimized or maximized.
3. **Constraints:** Specify physical limits, budgets, capacities, and rules.
4. **Types & data:** Determine variable types (continuous/integer/binary) and fixed parameters.
5. **Classification:** Identify problem class along the 4 axes (continuous/discrete, linear/nonlinear, convex/non-convex, constrained/unconstrained).
6. **Solver:** Select an algorithm matching the problem class.

### C. Word-Problem Modeling (`theory.docx` Q2 — Cloud Server Mock, 20 pts)
- *Prompt:* Server A (40 req/s, 100 W, max 8), Server B (60 req/s, 150 W, max 6), demand $\ge 600$ req/s, minimize power.
- *Model:* $\min 100 x_A + 150 x_B$ s.t. $40 x_A + 60 x_B \ge 600$, $0 \le x_A \le 8$, $0 \le x_B \le 6$, $x_A, x_B \in \mathbb{Z}_{\ge 0}$.
- *Class & Solver:* Discrete (integer), linear, constrained (**ILP**) $\rightarrow$ Branch-and-Bound (or Simplex if relaxed to continuous LP).

### D. 4-Axis Classification & Algorithm Matching (`theory.docx` Q4, 15 pts)
| Problem | Classification | Algorithm |
|---|---|---|
| $\min x^2 + y^2$ | Continuous, nonlinear, convex, unconstrained | Gradient Descent / Newton |
| $\max 3x+5y$, $x+y \le 10, x,y \ge 0$ | Continuous, linear, convex, constrained | Simplex / Interior-Point |
| Assign 10 tasks to 3 processors | Discrete, linear, constrained (ILP) | Branch-and-Bound |
| $\min (x^2 - 1)^2$ | Continuous, nonlinear, non-convex, unconstrained | Gradient-based (local) / multi-start |

### E. Convexity & Curvature Quick Checks (Week 2)
- **Chord test (Jensen):** $f(\lambda x + (1-\lambda)y) \le \lambda f(x) + (1-\lambda)f(y)$.
- **Hessian test:** For a symmetric Hessian, use eigenvalues; strictly positive leading principal minors certify PD. For PSD, nonnegative leading minors alone are insufficient; all principal minors must be nonnegative. Watch for the saddle trap $x^2 + 3xy + 2y^2$!
- **Duality & Complementary Slackness (Week 4):** Write dual LP, verify $c^\top x = b^\top y$, check $y_i s_i = 0$.
- **GD & Newton by Hand (Weeks 5–6):** 2–3 iterations of $x - \alpha f'(x)$ and $x - f'(x)/f''(x)$.

## Cross-Links
- [Problem Formulation & Taxonomy](../concepts/problem-formulation-and-taxonomy.md)
- [Linear Programming & Simplex](../concepts/linear-programming-and-simplex.md)
- [Duality & Sensitivity Analysis](../concepts/duality-and-sensitivity.md)
- [Unconstrained Optimization](../concepts/unconstrained-optimization.md)
