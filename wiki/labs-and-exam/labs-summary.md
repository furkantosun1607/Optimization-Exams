---
title: Labs Summary & Reusable Code Patterns
category: labs
sources:
  - docs/27G_CSE413_5013_OptimizationTheory_Lab01.ipynb
  - docs/27G_CSE413_5013_OptimizationTheory_Lab02.ipynb
  - docs/27G_CSE413_5013_Optimization_Theory_Week_03.pdf
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf
updated: 2026-12-10
tags: [python, numpy, scipy, pulp, grad-check, visualization, labs]
---

# Labs Summary & Reusable Code Patterns

## Lab 01 — Surfaces, Feasible Regions & `scipy.optimize`
> Source: `docs/27G_CSE413_5013_OptimizationTheory_Lab01.ipynb`

- **Vectorized LP Feasibility Check:** Represent $c^\top x$ and $Ax \le b$ as NumPy arrays; check feasibility with `np.all(A @ x <= b)` and `np.all(x >= 0)`.
- **Grid Evaluation & Contours:** Use `np.meshgrid` + `plt.contourf` / 3-D surfaces to visualize objective landscapes (e.g., quadratic bowl, Rosenbrock valley) and polygonal 2-D feasible sets.
- **Local vs. Global Traps:** Demonstrated on the bumpy 1-D function $g(x) = \sin(x) + 0.5\sin(2.5x) + 0.08x^2$, where local minima are found by a discrete neighbour check on a grid.
- **First solver calls:** `scipy.optimize.minimize(f_bowl, x0=[1.5, -1.0])` and `minimize(rosen, x0=[-1.2, 1.0], method="BFGS")`.
- **Exercise:** re-solve a 2-D LP by evaluating the objective at the polygon vertices (`verts`). This previews the Fundamental Theorem of LP.

## Lab 02 — Gradients, Curvature, Convexity & Numerical Reality
> Source: `docs/27G_CSE413_5013_OptimizationTheory_Lab02.ipynb`

### Key Exercises & Insights
1. **Mean vs. Median vs. Midrange (`a = [1, 2, 3, 4, 100]`):**
   - $L_2$ minimizer = **Mean** ($22.0$ — pulled by outlier)
   - $L_1$ minimizer = **Median** ($3.0$ — robust to outlier)
   - $L_\infty$ minimizer = **Midrange** ($\frac{\min + \max}{2} = 50.5$ — minimizes worst deviation)
2. **Stationary Point Classification:** Use `np.linalg.eigvalsh(H)` to classify minimum (all $>0$), maximum (all $<0$), saddle (mixed signs), or degenerate (zero eigenvalue).
3. **Hilbert Matrix Conditioning:** $H_{ij} = 1/(i+j-1)$ confirms the $\log_{10}\kappa$ digit-loss rule across $n \in \{3, 6, 9, 12\}$.
4. **Complex-Step Derivative (Stretch):** `np.imag(f(x + 1j*h)) / h` avoids subtraction completely, staying machine-accurate down to $h = 10^{-200}$.

### Reusable `grad_check` Snippet (Week 2, Slide 31)
```python
import numpy as np

def grad_check(f, grad, x, h=6e-6):
    g, g_hat = grad(x), np.zeros_like(x, dtype=float)
    for i in range(x.size):
        e = np.zeros_like(x, dtype=float)
        e[i] = h
        g_hat[i] = (f(x + e) - f(x - e)) / (2 * h)
    denom = np.linalg.norm(g) + np.linalg.norm(g_hat)
    return 0.0 if denom == 0.0 else np.linalg.norm(g - g_hat) / denom
# Example diagnostic thresholds; test multiple points and step sizes.
```

## Modeling & Solver Pattern from Week 4 (PuLP / CBC / HiGHS)
> Source: `docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf` (Slide 16)

```python
import pulp as pl

m = pl.LpProblem("job_mix", pl.LpMaximize)
x1 = pl.LpVariable("batch", lowBound=0)
x2 = pl.LpVariable("interactive", lowBound=0)
m += 3 * x1 + 5 * x2
m += x1 <= 4, "accel"
m += 2 * x2 <= 12, "memory"
m += 3 * x1 + 2 * x2 <= 18, "cpu"
m.solve(pl.PULP_CBC_CMD(msg=0))
# Duals & slacks: {n: (c.pi, c.slack) for n, c in m.constraints.items()}
```
For the [Exam Timetabling Project](../project/exam-timetabling-project.md), PuLP uses `cat="Binary"` for binary variables and can target a selected MILP backend. OR-Tools MPSolver and CP-SAT have different APIs; their models are not obtained by changing only this PuLP argument. CP-SAT also requires integer modeling. The [algorithm guide](../project/algorithms-and-validation.md) explains the distinction.

The guarded `grad_check` above is an adapted wiki helper, not a verbatim notebook extract. A small discrepancy is evidence at tested points, not a universal proof. Complex-step checks require analytic complex-compatible operations; see [Numerical Reality](../concepts/numerical-reality.md).

## Cross-Links
- [Numerical Reality](../concepts/numerical-reality.md)
- [Duality & Sensitivity Analysis](../concepts/duality-and-sensitivity.md)
- [Exam Timetabling Project Blueprint](../project/exam-timetabling-project.md)
