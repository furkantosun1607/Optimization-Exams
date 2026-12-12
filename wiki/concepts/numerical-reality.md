---
title: Numerical Reality in Optimization
category: concept
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_02.pdf
  - docs/27G_CSE413_5013_OptimizationTheory_Lab02.ipynb
updated: 2026-12-10
tags: [floating-point, cancellation, vectorization, finite-differences, conditioning]
---

# Numerical Reality in Optimization

> Sources: `docs/27G_CSE413_5013_Optimization_Theory_Week_02.pdf` (Slides 26–31), `docs/27G_CSE413_5013_OptimizationTheory_Lab02.ipynb`

Real numbers have infinitely many digits; IEEE-754 `float64` has ~16 decimal digits ($\varepsilon_{\text{mach}} \approx 2.22 \times 10^{-16}$).

## 1. Floating Point & Catastrophic Cancellation
- `0.1 + 0.2 == 0.3` is `False` (`0.30000000000000004`). Use scale-appropriate tolerances for approximate numerical equality (`math.isclose` / `np.allclose`); exact integer identifiers and counts have different semantics.
- **Catastrophic Cancellation:** Subtracting nearly equal numbers wipes out leading significant digits and leaves rounding noise.
  - Example at $x = 10^{-8}$: naive $(1 - \cos x)/x^2 \to 0.0$ (100% error), whereas rewritten $2\sin^2(x/2)/x^2 \to 0.5$ (exact).
  - **Log-Sum-Exp Shift Trick:** $\log(e^{1000} + e^{1000})$ overflows naively; factoring out $m = \max_i x_i$ yields $m + \log\sum e^{x_i - m} \approx 1000.6931$.

## 2. Vectorization (Example Timings)
- The slide example replaces Python loops with NumPy matrix–vector operations (`a @ b`, `2 * A.T @ (A @ x - b)`) and reports ~190 ms versus ~0.15 ms for a $10^6$-element dot product. Hardware, array sizes, memory layout and threading determine actual speedup; measure in the project environment.

## 3. Finite Differences & the Gradient-Check Ritual
- **Forward difference:** $(f(x+h)-f(x))/h$, truncation error $O(h)$, optimal $h \approx \sqrt{\varepsilon} \approx 1.5 \times 10^{-8}$ (error $\sim 6\times 10^{-9}$).
- **Central difference:** $(f(x+h)-f(x-h))/(2h)$, truncation error $O(h^2)$, optimal $h \approx \varepsilon^{1/3} \approx 6 \times 10^{-6}$ (error $\sim 7\times 10^{-13}$).
- **V-Curve:** Making $h$ too small increases roundoff error ($\propto \varepsilon/h$); making $h$ too large increases truncation error.
- **Complex-Step Trick (Lab 02 Stretch):** $f'(x) \approx \operatorname{Im} f(x + ih)/h$ avoids subtractive cancellation for functions with an appropriate analytic complex extension and implementations that preserve the imaginary part. `abs`, comparisons, clipping and real casts can invalidate it; it is not a general checker for discrete timetabling costs.
- **Relative Error Ritual:** Compute $\|g - \hat{g}\| / (\|g\| + \|\hat{g}\|)$:
  - $< 10^{-6}$: useful evidence of agreement at the tested point, not a proof everywhere.
  - $> 10^{-3}$: investigate a bug, scaling, nonsmoothness or finite-difference step size. If both norms are zero, report zero discrepancy instead of dividing by zero. The quoted finite-difference steps/errors above are scale-dependent examples for sufficiently smooth functions.

## 4. Conditioning ($\kappa$)
- For nonsingular $A$, $\kappa(A)=\|A\|\|A^{-1}\|$ in the selected norm; in the 2-norm it is $\sigma_{\max}/\sigma_{\min}$. The eigenvalue ratio $\lambda_{\max}/\lambda_{\min}$ applies to symmetric positive definite matrices. A singular matrix has infinite condition number.
- **Rule of thumb:** You lose approximately $\log_{10}\kappa$ digits of accuracy.
  - Example (Slide 30): $A = \begin{bmatrix}1 & 1\\ 1 & 1.0001\end{bmatrix}$ has $\kappa \approx 40{,}002$; a $0.0035\%$ perturbation in $b$ causes a $100\%$ jump in $x$ from $(1,1)$ to $(0,2)$.
  - Hilbert matrices $H_{ij} = 1/(i+j-1)$ (Lab 02 Exercise 3) rapidly lose all 16 digits by $n=12$.
- Conditioning controls **both** numerical accuracy and gradient descent convergence speed (see [Unconstrained Optimization](unconstrained-optimization.md)).

## Cross-Links
- [Experiment Protocol](../project/experimental-protocol.md) *(solver tolerances and independent validation)*
- [Calculus, Curvature & Convexity](calculus-curvature-and-convexity.md)
- [Unconstrained Optimization](unconstrained-optimization.md)
- [Labs Summary & Code Patterns](../labs-and-exam/labs-summary.md)
