---
title: Unconstrained Optimization (Gradient Descent, Newton & Quasi-Newton)
category: concept
sources:
  - docs/27G_CSE413_5013_OptimizationTheory_Week05.pdf
  - docs/27G_CSE413_5013_OptimizationTheory_Week06.pdf
updated: 2026-12-10
tags: [gradient-descent, backtracking, scaling, newton, bfgs, l-bfgs, rosenbrock]
---

# Unconstrained Optimization: Gradient Descent, Newton & BFGS

> Sources: `docs/27G_CSE413_5013_OptimizationTheory_Week05.pdf` (Slides 1–22), `docs/27G_CSE413_5013_OptimizationTheory_Week06.pdf` (Slides 1–21)

## 1. Gradient Descent (Week 5)
**Core Update:**
$$x_{k+1} = x_k - \alpha \nabla f(x_k)$$
- **Step Size $\alpha$ Cliff:** On $f(x) = (x-3)^2$ (curvature $2$), $\alpha = 0.5$ solves in 1 step, $\alpha = 0.25$ halves error per step, $\alpha = 1.0$ bounces forever, and $\alpha > 1.0$ explodes. In general, safe $\alpha$ shrinks as curvature grows ($\alpha < 2/L$).
- **Backtracking Line Search (Slide 12):** Start with $\alpha = 1.0$; while $f(x - \alpha g) \ge f(x)$ (or Armijo sufficient decrease fails), set $\alpha \leftarrow \alpha / 2$.
- **Narrow Valleys & Feature Standardization (Slides 14–15):** High Hessian condition number $\kappa = \lambda_{\max}/\lambda_{\min}$ forces GD to zig-zag across steep walls (139 steps vs. 1 on a round bowl).
  - *Fix:* Standardize features `t_scaled = (t - t.mean()) / t.std()`. Sensor line-fitting drops from **171,784 steps to 1 step**!
- **Three Practical Stopping Rules (Slide 16):** Stop when **any** holds: (1) $\|\nabla f(x)\| < \epsilon_g$, (2) $|f(x_{k+1}) - f(x_k)| < \epsilon_f$, or (3) `step >= max_iters`.
- **Nudge Test (Slide 17):** Always verify analytic gradients via central differences (`grad_check`) to catch silent sign/factor bugs.

## 2. Newton's Method (Week 6)
**Core Idea:** Fit a local quadratic bowl (2nd-order Taylor) and jump straight to its stationary point:
$$x_{k+1} = x_k - [\nabla^2 f(x_k)]^{-1} \nabla f(x_k) \quad (\text{1-D: } x_{k+1} = x_k - f'(x_k)/f''(x_k))$$
- **Curvature-scaled step:** In 1-D the local Newton step uses $1/f''(x)$; this is not a generally optimal global learning rate. For an unconstrained PD quadratic, an exact Newton solve with a full step reaches the minimizer in one iteration. General nonlinear problems may need damping/backtracking.
- **Quadratic Convergence (Slides 6–7):** Near $x^*$, correct digits **double** every step (e.g., $\sqrt{2}$ to 8 decimals in 4 steps via $f(x) = x^3/3 - 2x$).
- **Immune to Narrow Valleys:** Accounts for curvature in every direction simultaneously.

### Two Catches of Pure Newton
1. **Can Walk Uphill / Converge to Saddles or Hilltops (Slides 9, 14):** Newton only seeks $\nabla f = 0$. When curvature is negative (e.g., $f(x)=x^4/4 - x^2$ at $x=0.5$, $f''=-1.25$), pure Newton steps *uphill*.
   - *Fix:* **Safeguarded / Damped Newton** — if $\nabla^2 f$ is not PD or the step fails to decrease $f$, fall back to a descent direction + backtracking.
2. **$O(n^2)$ Memory & $O(n^3)$ Solve Cost (Slide 15):** For $n = 10^6$ variables, storing the Hessian requires $10^{12}$ floats ($\approx 8\text{ TB}$).

## 3. Quasi-Newton: BFGS & L-BFGS (Week 6, Slides 16–18)
- **Secant Idea:** With $s_k=x_{k+1}-x_k$ and $y_k=\nabla f(x_{k+1})-\nabla f(x_k)$, a Hessian approximation $B_{k+1}$ satisfies $B_{k+1}s_k=y_k$. An inverse-Hessian approximation $H_{k+1}$ satisfies $H_{k+1}y_k=s_k$; vector division is not defined here. Curvature/line-search conditions matter for preserving positive definiteness.
- **BFGS:** Incrementally builds an $n \times n$ curvature approximation from gradients alone.
- **L-BFGS:** Stores only the last $m \approx 10$ `(s_k, y_k)` pairs $\Rightarrow O(mn)$ memory, scales to millions of variables; default workhorse in `scipy.optimize.minimize(..., method="L-BFGS-B")`.

### Method Benchmarks & Selection Guide (Slides 12, 17–18)
- **Rosenbrock ("Banana") Valley:** GD = 379 steps, BFGS = 34 steps, Newton = 21 steps.
- **Spam Filter (1,500 emails, 15 features):** GD = 171 steps, BFGS = 14 steps, Newton = 7 steps.
- **When to use what:**
  - Few variables ($n \lesssim 1{,}000$), cheap Hessian $\rightarrow$ **Safeguarded Newton**.
  - Thousands–millions of variables, smooth objective $\rightarrow$ **L-BFGS**.
  - Huge datasets / deep learning $\rightarrow$ **SGD / Adam** (Week 10).

## Cross-Links
- [Calculus, Curvature & Convexity](calculus-curvature-and-convexity.md)
- [Numerical Reality](numerical-reality.md)
- [Labs Summary & Code Patterns](../labs-and-exam/labs-summary.md)
