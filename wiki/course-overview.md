---
title: Course Overview & Roadmap
category: logistics
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf
  - wiki/project/project-requirements.md
updated: 2026-12-10
tags: [syllabus, roadmap, grading, policy]
---

# CSE 413 / 5013 — Optimization Theory & Applications

- **Institution:** Akdeniz University, Faculty of Engineering, Department of Computer Engineering
- **Term:** Fall 2026–2027
- **Instructor:** Dr. Taha Yiğit Alkan (`yigitalkan@akdeniz.edu.tr`)
- **Office Hours:** Wednesday 13:30–15:30, Artificial Intelligence and Data Science Application & Research Center

## Learning Outcomes
1. Model engineering problems as mathematical optimization problems.
2. Explain fundamental optimization algorithms with their theoretical foundations.
3. Certify the optimality of a solution using duality and KKT conditions and perform sensitivity analysis.
4. Apply optimization techniques to computer engineering problems.

## Assessment Breakdown
| Component | Weight | Scope & Rules |
|---|---|---|
| Midterm Exam | 30% | Week 8 (Weeks 1–7). One handwritten A4 formula sheet allowed. No AI tools. |
| Term Project | 30% | The user-supplied assignment confirms an IEEE-format paper of at most 10 pages, code producing every paper result, and a graphical abstract. GitHub is optional. The syllabus additionally confirms the Week 15 presentation (15 min + live demo). |
| Final Exam | 40% | Final exam week (Weeks 1–14). One handwritten A4 formula sheet allowed. No AI tools. |

## 15-Week Schedule & Ingestion Status
| Week | Topic | Lab / Deliverable | Wiki Status |
|---|---|---|---|
| 1 | Introduction: modeling, variables, objectives, constraints | Python/Jupyter, surfaces, contours, `scipy.optimize` | [Ingested](concepts/problem-formulation-and-taxonomy.md) |
| 2 | Mathematical foundations: norms, gradients, Taylor, convexity | `grad_check`, quadratic forms, numerical computing | [Ingested](concepts/calculus-curvature-and-convexity.md) & [Numerical Reality](concepts/numerical-reality.md) |
| 3 | Linear Programming I: geometry & Simplex method | Tableau simplex from scratch; bandwidth allocation | [Ingested](concepts/linear-programming-and-simplex.md) |
| 4 | Linear Programming II: duality, shadow prices, sensitivity | Duals with PuLP/CBC; RHS & objective ranging | [Ingested](concepts/duality-and-sensitivity.md) |
| 5 | Unconstrained Optimization I: gradient descent, step sizes | GD, Armijo/backtracking; sensor calibration | [Ingested](concepts/unconstrained-optimization.md) |
| 6 | Unconstrained Optimization II: Newton, BFGS, L-BFGS | Method race; `scipy.optimize` tour | [Ingested](concepts/unconstrained-optimization.md) |
| 7 | Lagrange multipliers and KKT conditions | KKT checker, water-filling, barrier IPM | Pending raw file |
| 8 | Convex optimization I: sets, functions, LP–QP–SOCP–SDP | Convexity tests, CVXPY intro | Pending raw file |
| 9 | Convex optimization II: CVXPY, DCP, dual variables | SVM, Markowitz, Lasso | Pending raw file |
| 10 | Stochastic gradient methods: SGD, momentum, Adam, proximal | From scratch, schedules, ISTA | Pending raw file |
| 11 | Optimization in ML/DL: backprop, autodiff | micrograd, NumPy MLP vs. PyTorch | Pending raw file |
| 12 | Integer programming: modeling, LP relaxation, B&B, cutting planes | B&B from scratch, Sudoku ILP, facility location | Pending raw file *(Key for Project)* |
| 13 | Dynamic programming & network optimization | Routing case study, value iteration | Pending raw file |
| 14 | Metaheuristics: SA, GA, PSO, ABC; VLSI applications | SA/GA/PSO/ABC shootout | Pending raw file *(Key for Project)* |
| 15 | Term project presentations (15 min + live demo) | Syllabus deliverables cell is “—”; submission deadline needs a separate announcement | [Project Blueprint](project/exam-timetabling-project.md) |

## Primary & Supplementary References
- Boyd, S., & Vandenberghe, L. (2004). *Convex Optimization*. Cambridge University Press.
- Nocedal, J., & Wright, S. J. (2006). *Numerical Optimization* (2nd ed.). Springer.
- Winston, W. L. (2004). *Operations Research: Applications and Algorithms* (4th ed.). Brooks/Cole.
- Taha, H. A. (2018). *Yöneylem Araştırması* (Trans. Ş. A. Baray & Ş. Esnaf). Literatür.
- Pınar, M. Ç. (2020). *Dışbükeylik ve Optimizasyon: Ders Notları*. Bilkent University.
- Karaboğa, D. (2014). *Yapay Zeka Optimizasyon Algoritmaları*. Nobel.

## Academic Integrity & AI Policy
- **Source check:** [Syllabus PDF, pages 1–2](../docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf), rechecked on 2026-12-10. The [assignment text supplied by the user](project/project-requirements.md) separately confirms the three project deliverables and four competencies; the proposed paper structure remains a recommendation. See the [delivery plan](project/paper-and-delivery-plan.md).
- AI tools are **permitted for learning and project support**, provided **how they were used is explicitly declared in the report**.
- Undeclared AI use is treated as plagiarism. All AI tools are strictly prohibited in exams.

## Cross-Links
- [Wiki Index](../index.md)
- [Midterm Preparation Notes](labs-and-exam/midterm-prep.md)
- [Exam Timetabling Project Blueprint](project/exam-timetabling-project.md)
