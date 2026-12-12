---
title: MILP Formulation Deep-Dive for Exam Timetabling
category: project
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf (Slides 17, 19)
  - docs/27G_CSE413_5013_Optimization_Theory_Week_02.pdf (Slides 19, 24)
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf (Slide 14)
  - Web research 2026-12-10 (see references.md)
updated: 2026-12-10
tags: [milp, formulation, linearization, clique-inequalities, lp-relaxation, np-hardness, decomposition]
---

# MILP Formulation Deep-Dive

> **Rol:** Bu sayfa bir İngilizce teknik referanstır. Asıl model [Matematiksel Model](mathematical-model.md) sayfasındadır; iki sayfa çelişirse o sayfa geçerlidir.
> Bu sayfanın kanonik sayfaya eklediği konular:
> - clique ve Hall kesmeleri,
> - mantık tabanlı Benders oda döngüsü,
> - gün sınırına duyarlı ve pencereli ceza formları,
> - **LP gevşetme sınırının neden ≈0 çıktığının analizi**,
> - NP-zorluk ispat taslağı.
>
> It supports **Section III (Problem Formulation)** of the paper.

## Notation
| Symbol | Meaning |
|---|---|
| $E$ | exams; $n_e$ = enrollment, $d_e$ = duration |
| $T = \{1,\dots,\lvert T\rvert\}$ | periods (date + time slot); $\text{day}(t)$ = the day of period $t$ |
| $R$ | rooms; $C_r$ = capacity |
| $G=(E,A)$ | **conflict graph**: $(i,j)\in A$ iff exams $i,j$ share at least one student |
| $w_{ij}$ | number of students taking both $i$ and $j$ |
| $S$ | number of students (Carter normalization) |
| $\mathcal{C}$ | a family of (maximal) cliques of $G$ |

## 1. Core assignment model (exams → periods)
$$x_{e,t}\in\{0,1\}, \qquad \sum_{t\in T} x_{e,t} = 1 \quad \forall e\in E$$

**Conflict constraints. Use the clique form, not only the pairwise form:**
$$\underbrace{x_{i,t}+x_{j,t}\le 1 \;\; \forall (i,j)\in A,\,t}_{\text{pairwise (weak)}} \qquad\Longrightarrow\qquad \underbrace{\sum_{e\in C} x_{e,t}\le 1 \;\; \forall C\in\mathcal{C},\,t}_{\text{clique (strong, facet-defining)}}$$
- **Why the clique form is stronger.** Take a triangle with $x=\tfrac12$ on every exam. It satisfies all three pairwise rows but violates the clique row ($1.5>1$). Maximal-clique inequalities define facets of the set-packing polytope (Padberg 1973).
- **Where to get cliques.** Use `networkx.find_cliques` (Bron–Kerbosch) or a greedy clique cover. Keep cliques of size ≥ 3 and keep pairwise rows only for edges that no clique covers.
- **Course link.** In Week 2, Slide 19, integer points are not a convex set. A tighter description of their convex hull gives a better LP bound for Branch-and-Bound (Week 12).

**Other hard rules (all linear):**
- Unavailable period, or $d_e >$ period length: fix $x_{e,t}=0$.
- Precedence "$e_1$ before $e_2$": $\sum_t t\,x_{e_1,t}+1\le\sum_t t\,x_{e_2,t}$.
- Coincidence (same period): $x_{e_1,t}=x_{e_2,t}\;\forall t$.
- Maximum exams per student per day: $\sum_{e\in E_s}\sum_{t\in D} x_{e,t}\le m$.

## 2. Room handling. Choose one of four options (a key modeling decision)
| Option | Variables | Exact when… | Size | Recommendation |
|---|---|---|---|---|
| **(A) Aggregated seats** $\sum_e n_e x_{e,t}\le \sum_r C_r$ | none extra | splitting and sharing are both allowed | tiny | relaxation only; needs Hall cuts |
| **(B) Single room, 3-index** $y_{e,r,t}$ with $\sum_r y_{e,r,t}=x_{e,t}$ | $\lvert E\rvert\lvert R\rvert\lvert T\rvert$ | always | 300×20×30 = 180k | department scale only |
| **(C) Splitting allowed** $y_{e,r,t}$ and seats $s_{e,r,t}\ge0$ | 2× (B) | always | large | when big exams span halls |
| **(D) Two-phase + Benders cuts** | $x$ only, then a small per-period GAP | with the no-good loop | small | **recommended main model** |

**Hall-type cuts for (A)/(D)** (Lach & Lübbecke 2012). These apply when rooms are exclusive and exams are not split. For each capacity threshold $c$:
$$\sum_{e:\,n_e>c} x_{e,t}\;\le\;\lvert\{r: C_r>c\}\rvert \quad\forall t, \qquad \sum_e x_{e,t}\le \lvert R\rvert$$
- When rooms are exclusive, assigning rooms within one period is a **bipartite matching**. Hall's condition on the $x$ variables then makes "time first, rooms second" **exact**.

**Logic-based Benders loop for (D)** (Hooker & Ottosson 2003):
1. Solve the $x$-model.
2. For each period, solve a small room problem (GAP / bin packing).
3. If period $t$ with exam set $S_t$ is infeasible, add the cut $\sum_{e\in S_t} x_{e,t}\le \lvert S_t\rvert-1$ (a minimal infeasible subset gives a stronger cut). Re-solve.

**Room-waste objective (fixes a draft bug).** With splitting, $(C_r-n_e)^+y_{e,r,t}$ is wrong. Use the seat variables instead: $\text{waste}=\sum_{r,t} C_r\,u_{r,t}-\sum_e n_e$, where $u_{r,t}\in\{0,1\}$ means "room $r$ is open at $t$".

## 3. Soft constraints: correct linearizations
Products such as $x_{i,t}\,x_{j,t'}$ are **bilinear and non-convex** (Week 2, Slide 24: "products of variables are the #1 convexity-breaker"). Every penalty below uses an auxiliary variable $\ge$ a sum minus 1. Since the objective is minimized with positive weights, the auxiliaries can be **continuous in $[0,1]$**.

### 3a. Carter / Toronto proximity (exams $k$ periods apart)
$$\text{cost}=\frac{1}{S}\sum_{(i,j)\in A} w_{ij}\sum_{k=1}^{5} 2^{5-k}\,p_{ij k}$$
**Recommended form.** It is aggregated per pair, covers **both orders** in one row, and is valid because $x_{j,t-k}+x_{j,t+k}\le 1$:
$$p_{ijk}\;\ge\;x_{i,t}+x_{j,t-k}+x_{j,t+k}-1 \qquad \forall (i,j)\in A,\;k\in\{1..5\},\;t$$
- Variables: $\lvert A\rvert\cdot 5$ (instead of $\lvert A\rvert\cdot\lvert T\rvert\cdot 5$ in the naive form).
- Example: 500 exams at 10 % density gives $\lvert A\rvert\approx 12.5$k. The naive form needs about 1.9 M variables; this one needs about 62.5 k.
- Carter weights ignore day boundaries. They count raw period distance.

### 3b. Day-aware penalties (ITC-2007 style; better for a real Akdeniz schedule)
Let $B=\{(t,t+1):\text{day}(t)=\text{day}(t+1)\}$ be the consecutive periods within one day.
- **Two in a row (back-to-back on the same day):**
  $$b_{ij}\ge x_{i,t}+x_{i,t+1}+x_{j,t}+x_{j,t+1}-1\quad\forall (t,t+1)\in B$$
  This is valid because $x_{i,t}+x_{j,t}\le1$ by the conflict constraint.
- **Two in a day (same day, not adjacent):** use pairs $(t,t')$ on the same day with $\lvert t-t'\rvert\ge2$, or the stronger window form $d_{ij}\ge\sum_{t\in D}(x_{i,t}+x_{j,t})-1$ for each day $D$.
- **Period spread $g$:** $s_{ij}\ge x_{i,t}+\sum_{t'\in(t,t+g]}x_{j,t'}-1$, plus the symmetric row.
- **Front load (large exams early):** $\sum_{e\in E_{\text{big}}}\sum_{t\in T_{\text{late}}} x_{e,t}$.

### 3c. Per-student / per-cohort window aggregation (the best LP bound)
For each student, or each **group of students with identical exam sets** (weighted by group size), and each day $D$:
$$u_{s,D}\ge \sum_{e\in E_s}\sum_{t\in D}x_{e,t}-1,\quad u\ge0$$
⚠ This counts "exams beyond the first per day", not pairs. It equals the pairwise count only when a student has at most 2 exams in the window. State this choice in the paper.

## 4. The LP-relaxation insight (a strong result for Section VI)
- **Pairwise penalty forms have a near-zero LP bound.** Setting $x_{e,t}=1/\lvert T\rvert$ everywhere makes $x_{i,t}+x_{j,t+k}-1 = 2/\lvert T\rvert-1<0$, so every $p=0$. The root LP bound of the proximity term is therefore **0**. Clique rows do not fix this, because $x=1/\lvert T\rvert$ still satisfies them when $\lvert C\rvert\le\lvert T\rvert$.
- **Window/student forms** give $\sum\approx \lvert E_s\rvert\cdot\lvert D\rvert/\lvert T\rvert$, which can exceed 1. Example: 6 exams, 15 periods, 3 per day gives 1.2. The LP bound becomes positive.
- **Experiment table to report.** Root LP bound and final MIP gap for: pairwise, clique, and clique + window. This explains the MIP gaps rather than just reporting them, which is exactly the course's "judge the result critically" goal. Arbaoui, Boufflet & Moukrim (2015) used compact ITC-2007 reformulations and clique preprocessing of this kind.

## 5. Symmetry breaking and preprocessing
- **Infeasibility test:** clique number $\omega(G)\le\chi(G)$, so $\omega(G)>\lvert T\rvert$ proves the instance infeasible before any solve.
- **Pure coloring (no period costs):** fix the exams of a maximum clique to periods $1..\omega$.
- **With proximity costs:** only reversal symmetry $t\mapsto\lvert T\rvert+1-t$ remains (if days are symmetric). Break it with $\sum_t t\,x_{e^*,t}\le(\lvert T\rvert+1)/2$ for one chosen exam $e^*$.
- **Identical rooms:** aggregate them into room types $k$ with count $m_k$, then use $\sum_e y_{e,k,t}\le m_k$.
- **Implied conflicts:** two exams too large to share a period become a new edge. This enlarges cliques (Arbaoui et al. 2015).

## 6. Complexity (NP-hardness proof sketch for Section III)
**Decision version:** given exams, enrollments, $\lvert T\rvert$ periods and unlimited seats, is there a clash-free timetable?

**Reduction from $k$-COLORING** (NP-complete for $k\ge3$; Karp 1972):
1. Build one exam per vertex.
2. Build one student per edge $\{u,v\}$, enrolled in $u$ and $v$.
3. Set $\lvert T\rvert=k$.
4. A clash-free timetable is exactly a proper $k$-coloring, and the construction is polynomial.

**Consequences:**
- The decision version is NP-complete, and every optimization version is **NP-hard**.
- Even the room phase alone contains **bin packing** (strongly NP-hard).
- Minimizing the number of periods equals computing $\chi(G)$, which is inapproximable within $\lvert V\rvert^{1-\varepsilon}$ (Zuckerman 2007).

**Course classification (Week 1, 4 axes):** discrete · linear · non-convex feasible set · constrained → **MILP / ILP** → Branch-and-Bound (Week 12) or metaheuristics (Week 14).

## 7. Bugs fixed from the first draft
(These were also found and fixed independently in [mathematical-model.md](mathematical-model.md) and recorded in [wiki-audit.md](wiki-audit.md).)
1. The proximity linearization $z\ge x_{e_1,t}+x_{e_2,t+k}-1$ covered **only one order** ($e_1$ before $e_2$). Fixed in §3a.
2. The draft labelled the $2^{5-k}$ penalty "ITC-2007". It is the **Carter/Toronto** penalty. ITC-2007 uses TwoInARow / TwoInADay / PeriodSpread (§3b).
3. The room-waste term $(C_r-n_e)^+y_{e,r,t}$ is wrong when exams split across rooms. Fixed in §2.

## Cross-Links
- [Project Blueprint (hub)](exam-timetabling-project.md)
- [Solvers & Python Tooling](solvers-and-tooling.md)
- [Heuristics, Metaheuristics & Matheuristics](heuristics-and-metaheuristics.md)
- [Calculus, Curvature & Convexity](../concepts/calculus-curvature-and-convexity.md) (bilinear trap, non-convex integer sets)
- [Duality & Sensitivity](../concepts/duality-and-sensitivity.md) (why ILP duals are not prices)
- [References](references.md)
