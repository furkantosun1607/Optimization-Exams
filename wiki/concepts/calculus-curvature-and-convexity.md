---
title: Calculus, Curvature & Convexity
category: concept
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_02.pdf
updated: 2026-12-10
tags: [norms, gradient, jacobian, hessian, taylor, quadratic-forms, convexity, dcp]
---

# Calculus, Curvature & Convexity

> Source: `docs/27G_CSE413_5013_Optimization_Theory_Week_02.pdf` (Slides 1–25, 32)

## 1. Vectors, Inner Products & Norms
- **Inner product:** $x^\top y = \|x\|\|y\|\cos\theta$. By Cauchy–Schwarz, $|x^\top y| \le \|x\|\|y\|$.
- **First-order descent condition:** For differentiable $f$, $\nabla f(x)^\top p < 0$ guarantees decrease for sufficiently small positive steps. At a stationary point this test is inconclusive. In the Euclidean norm, the negative gradient gives the steepest descent direction when the gradient is nonzero.
- **Three Norms** ($\|v\|_\infty \le \|v\|_2 \le \|v\|_1$):
  - **$L_2$ (Euclidean):** $\sqrt{\sum v_i^2}$ — differentiable away from zero; its squared form is smooth everywhere (least squares, ridge, GD step length).
  - **$L_1$ (Manhattan):** $\sum |v_i|$ — corners on axes, promotes **sparsity** and forgives outliers (Lasso, median).
  - **$L_\infty$ (Max):** $\max_i |v_i|$ — penalizes the **single worst entry** (minimax design, worst-case fairness).
  - *Modeling takeaway:* Choosing the norm **is** choosing the objective (e.g., nearest server flips across $L_1, L_2, L_\infty$; mean vs. median vs. midrange in [Lab 02](../labs-and-exam/labs-summary.md)).

## 2. Gradient, Jacobian & Hessian
- **Gradient $\nabla f(x)$:** Vector of first partial derivatives; perpendicular to contours; $\nabla f(x^*) = 0$ is necessary (not sufficient) for an interior minimum.
  - **Gradient Cookbook (Slide 9):**
    - $a^\top x + b \;\Rightarrow\; a$
    - $x^\top A x \;\Rightarrow\; (A + A^\top)x$ ($2Ax$ if $A$ symmetric)
    - $\frac{1}{2}x^\top Q x - b^\top x \;\Rightarrow\; Qx - b$ when $Q$ is symmetric
    - $\|Ax - b\|_2^2 \;\Rightarrow\; 2A^\top(Ax - b)$ (Normal equations: $A^\top A x = A^\top b$)
    - $\log \sum e^{x_i} \;\Rightarrow\; \text{softmax}(x)$
- **Jacobian $J$ & Chain Rule:** For $F: \mathbb{R}^n \to \mathbb{R}^m$, row $i$ is $\nabla F_i^\top$. For pipeline $h(x) = f(F(x))$, $\nabla h = J^\top \nabla f$ (the exact foundation of backpropagation).
- **Hessian $\nabla^2 f(x)$:** Symmetric $n \times n$ matrix of second partials; real eigenvalues represent extreme curvatures.
  - **Condition number:** For a symmetric positive definite Hessian in the 2-norm, $\kappa = \lambda_{\max}/\lambda_{\min}$. Rosenbrock at $(1,1)$ has $\kappa \approx 2508$ (a narrow canyon); the eigenvalue ratio is not the general formula for arbitrary matrices.
  - **Saddle Trap (Slide 12):** $g(x,y) = x^2 + 3xy + 2y^2$ has all positive coefficients and $\nabla g(0,0)=0$, yet $\det(\nabla^2 g) = 8 - 9 = -1 < 0$ (eigenvalues $-0.16, 6.16$) $\Rightarrow$ **saddle point**, not a minimum!

## 3. Taylor Models & Quadratic Forms
- **2nd-Order Taylor Model:** $f(x+p) \approx f(x) + \nabla f(x)^\top p + \frac{1}{2}p^\top \nabla^2 f(x) p$.
  - Models are **local**: on Rosenbrock at $(-1,1)$ with $p=(0.1, 0.05)$, linear Taylor predicts drop to $3.60$ while truth rises to $9.37$ (quadratic predicts $9.86$).
- **Quadratic Form $q(x) = x^\top A x$ ($A$ symmetric):**
  - **Positive Definite (PD):** all $\lambda_i > 0 \Rightarrow$ bowl, unique minimum at $Qx = b$ for $\frac{1}{2}x^\top Qx - b^\top x$.
  - **Positive Semidefinite (PSD):** all $\lambda_i \ge 0$; this includes PD matrices. If at least one eigenvalue is zero, the quadratic form has a flat direction.
  - **Indefinite:** mixed signs $\Rightarrow$ saddle.
- **Three PD Tests (Slide 16):**
  1. Eigenvalues: `np.linalg.eigvalsh(A) > 0` (also yields $\kappa$).
  2. Sylvester's criterion for a real symmetric matrix: all **leading** principal minors $D_k>0$ iff PD (hence also PSD). For PSD, all principal minors must be nonnegative; testing only nonnegative leading minors is insufficient, e.g. $\operatorname{diag}(0,-1)$ passes that weaker test but is not PSD.
  3. Cholesky factorization $A = LL^\top$: `np.linalg.cholesky(A)` succeeds iff PD (fastest in solvers).

## 4. Convexity: The Great Watershed
- **Convex Set $C$:** $\lambda x + (1-\lambda)y \in C$ for all $x,y \in C, \lambda \in [0,1]$. Preserved by **intersections** and affine maps (so polyhedra $Ax \le b$ are convex), **not** by unions. *Crucial:* Integer lattice points of a polyhedron are **not** convex (Slide 19).
- **Convex Function (Jensen / Chord Test):** $f(\lambda x + (1-\lambda)y) \le \lambda f(x) + (1-\lambda)f(y)$.
- **First-Order Test:** $f(y) \ge f(x) + \nabla f(x)^\top(y-x)$ (tangent is a global under-estimator $\Rightarrow \nabla f(x^*)=0$ guarantees global min).
- **Second-Order Test:** On an open convex domain, a twice continuously differentiable function is convex iff its Hessian is PSD everywhere. PD everywhere is sufficient for strict convexity; a minimizer is then unique **if it exists**. Strict convexity alone does not guarantee attainment (e.g., $e^x$ on $\mathbb R$).
- **Calculus of Convexity (DCP Rules, Slide 24):**
  - Blocks: affine, norms, $e^x$, $-\log x$, $\frac{1}{2}x^\top Q x$ ($Q$ PSD), log-sum-exp.
  - Preserved by: (1) nonnegative weighted sums, (2) composition with affine maps $f(Ax+b)$, (3) pointwise maximum $\max_i f_i(x)$.
  - **#1 Convexity Breaker:** Bilinear products $x \cdot y$ (eigenvalues $-1, +1$).
- **Slide 25 experiment:** The illustrated convex example has 9/9 starts reaching its global minimum; the non-convex example $x^4/4 - x^2 + 0.3x$ splits starts 5–4 between minima. These are example outcomes, not universal convergence guarantees. Convex objectives may have multiple global minimizers, and algorithm convergence requires its own assumptions.

## Cross-Links
- [Integer Programming & Bounds](integer-programming-and-bounds.md) *(convex relaxation versus binary feasibility)*
- [Exam Model](../project/mathematical-model.md) *(average penalty versus minimax fairness)*
- [Numerical Reality](numerical-reality.md)
- [Unconstrained Optimization](unconstrained-optimization.md)
- [Labs Summary & Code Patterns](../labs-and-exam/labs-summary.md)
