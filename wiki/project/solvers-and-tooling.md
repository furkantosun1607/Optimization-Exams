---
title: Solvers & Python Tooling for the Exam Timetabling Project
category: project
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf (Slides 15-16)
  - Web research 2026-12-10 (solver docs; see references.md)
updated: 2026-12-10
tags: [highs, pulp, cbc, cp-sat, ortools, scip, gurobi, mip-gap, python]
---

# Solvers & Python Tooling

> **Rol:** İngilizce teknik referans. Yöntem seçimi ve doğrulama akışı [Algoritmalar ve Doğrulama](algorithms-and-validation.md) sayfasında, deney kuralları [Deney Protokolü](experimental-protocol.md) sayfasında kanoniktir.
> Bu sayfa şunları ekler:
> - solver karşılaştırması,
> - kurulum komutları,
> - tek tip gap formülü,
> - CP-SAT ve PuLP+HiGHS iskeletleri,
> - durum (status) yönetimi.

> **Environment check (2026-12-10):** the workspace runs Python **3.13.3**. `pulp`, `highspy` and `ortools` are **not installed** yet. Run `pip install pulp highspy ortools networkx numpy scipy pandas matplotlib pytest`.
> ⚠ API names below come from the documentation and have **not been run yet**. Verify them with a smoke test (TDD rule in [AGENTS.md](../../AGENTS.md)).

## 1. Solver comparison
| Tool | Install | License | Strength | Time limit / bound / gap |
|---|---|---|---|---|
| **HiGHS** (`highspy`) | `pip install highspy` | MIT | Best open-source LP; good MIP; also runs `scipy.optimize.milp` | `h.setOptionValue("time_limit",60)`; `h.getInfo().mip_dual_bound`, `.mip_gap` |
| **PuLP + CBC / HiGHS** | `pip install pulp` | MIT (CBC: EPL) | Same syntax as Week 4 Slide 16; easy to teach | `PULP_CBC_CMD(timeLimit=60, gapRel=0.0)`; `pulp.HiGHS(timeLimit=60)` → `prob.solverModel.getInfo()` ⚠ |
| **OR-Tools CP-SAT** | `pip install ortools` | Apache-2.0 | SAT + LP + LNS portfolio, often **the strongest on Boolean timetabling models**; integer coefficients only | `max_time_in_seconds`, `num_workers`; `objective_value`, `best_objective_bound` |
| **SCIP** (`pyscipopt`) | `pip install pyscipopt` | Apache-2.0 | Fully open branch-and-cut; custom cut callbacks (clique separator) | `limits/time`; `getPrimalbound()`, `getDualbound()`, `getGap()` |
| **Gurobi** | `pip install gurobipy` | Free academic license (pip build is limited to 2000 vars/cons) | Strongest commercial MIP | `TimeLimit`; `ObjVal`, `ObjBound`, `MIPGap` |
| Pyomo | `pip install pyomo` | BSD | Solver-agnostic modeling layer | `SolverFactory("appsi_highs")` |

**Recommendation:** use one model and two engines, **HiGHS (MILP, Branch-and-Cut) vs CP-SAT (constraint programming)**. Both are free, and the comparison is itself a result. Use Gurobi only as an optional "reference bound" on a single machine.

## 2. Gap: compute it yourself, the same way for every method
Solvers define the gap differently:
- Gurobi: $\lvert P-D\rvert/\lvert P\rvert$
- SCIP: $\lvert P-D\rvert/\min(\lvert P\rvert,\lvert D\rvert)$
- CP-SAT: reports no gap.

Report one formula for everyone:
$$\text{gap}=\frac{UB-LB}{\max(\lvert UB\rvert,10^{-9})}$$
**Certifying a metaheuristic:** an SA result with value $V$ is within $(V-LB)/V$ of the optimum for *any* valid lower bound $LB$. This is the bridge from Week 12 (bounds) to Week 14 (heuristics).

## 3. Code skeletons
### CP-SAT
```python
from ortools.sat.python import cp_model
m = cp_model.CpModel()
x = {(e, t): m.new_bool_var(f"x_{e}_{t}") for e in E for t in T}
for e in E:
    m.add_exactly_one(x[e, t] for t in T)
for C in cliques:                       # clique form of the conflict constraints
    for t in T:
        m.add_at_most_one(x[e, t] for e in C)
for t in T:                             # aggregated seats (+ Hall cuts)
    m.add(sum(n[e] * x[e, t] for e in E) <= total_seats)
b = {}
for (i, j), w in conflicts.items():     # same-day back-to-back penalty
    b[i, j] = m.new_bool_var(f"b_{i}_{j}")
    for t in T[:-1]:
        if day[t] == day[t + 1]:
            m.add_bool_or([x[i, t].Not(), x[j, t + 1].Not(), b[i, j]])
            m.add_bool_or([x[j, t].Not(), x[i, t + 1].Not(), b[i, j]])
m.minimize(sum(w * b[i, j] for (i, j), w in conflicts.items()))
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = 60
s.parameters.num_workers = 8
s.parameters.random_seed = 0
st = s.solve(m)
ub, lb = s.objective_value, s.best_objective_bound
```

### PuLP + HiGHS (same model; Week 4 style)
```python
import pulp
prob = pulp.LpProblem("exam", pulp.LpMinimize)
x = pulp.LpVariable.dicts("x", (E, T), cat="Binary")
b = {(i, j): pulp.LpVariable(f"b_{i}_{j}", 0, 1) for (i, j) in conflicts}   # continuous is fine
prob += pulp.lpSum(w * b[i, j] for (i, j), w in conflicts.items())
for e in E:
    prob += pulp.lpSum(x[e][t] for t in T) == 1
for C in cliques:
    for t in T:
        prob += pulp.lpSum(x[e][t] for e in C) <= 1
# ... back-to-back rows as in formulation-deep-dive.md §3b
prob.solve(pulp.HiGHS(msg=False, timeLimit=60, gapRel=0.0))
print(pulp.LpStatus[prob.status], prob.sol_status)   # sol_status 2 = feasible, not proven optimal
```
- **Fallback when the bound is not exposed:** export with `prob.writeMPS("m.mps")`, then use `highspy`: `h.readModel("m.mps"); h.run(); h.getInfo()`.
- **LP relaxation bound:** build the same model with `cat="Continuous"`. This gives the "pairwise vs clique vs window" table in [formulation-deep-dive.md §4](formulation-deep-dive.md).

## 4. Sensitivity: re-solve instead of reading duals
Week 4, Slide 14 says duals come from the LP relaxation and are not well defined after Branch-and-Bound. So:
- Sweep **number of days**, **room capacity / one room removed**, **penalty weights**, and **max exams per student per day**.
- Re-solve with a **warm start** (CP-SAT `m.add_hint`, HiGHS `setSolution`, Gurobi `Start`).
- Plot Δobjective and Δfeasibility. These are the integer analogue of Week 4's piecewise-linear $z^*(b)$ curve.

## 5. Status handling (Week 3, Slide 10: "your code must handle all outcomes")
| Outcome | Meaning in our project | Action |
|---|---|---|
| OPTIMAL | gap = 0 | report |
| FEASIBLE / time limit | UB found, LB < UB | report gap |
| INFEASIBLE | e.g. $\omega(G)>\lvert T\rvert$ or not enough seats | run a preprocessing check and report which constraint |
| UNKNOWN | no incumbent within the time limit | fall back to a heuristic start (warm start) |

## Cross-Links
- [Formulation Deep-Dive](formulation-deep-dive.md)
- [Experiment Methodology](experiment-methodology.md)
- [Duality & Sensitivity](../concepts/duality-and-sensitivity.md)
- [Labs Summary (PuLP pattern)](../labs-and-exam/labs-summary.md)
