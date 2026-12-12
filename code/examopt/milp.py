"""Period-assignment MILP (scipy.optimize.milp -> HiGHS) with exact room check and no-good cuts.

Room feasibility is enforced by an OUTER LOOP, not a solver callback (highspy offers
no lazy-constraint callback): solve -> room DP per period -> add no-good rows for
failing period sets -> rebuild and re-solve (<= max_rounds). time_limit is a wall-clock
budget for the whole loop (model build + every HiGHS call + oracle checks); each HiGHS
call receives the remaining time.

x[e,t] binary; clique constraints for conflicts; aggregated room-count/seat
relaxations per period; proximity linearised as
    z[i,j,t,d] >= x[i,t] + x[j,t-d] + x[j,t+d] - 1,  z >= 0,
which equals the indicator of |t_i - t_j| = d at integer points (j occupies one period).
"""
from __future__ import annotations

import time

import numpy as np
import highspy
from scipy.optimize import Bounds, LinearConstraint
from scipy.sparse import coo_matrix

from .data import LABS, Instance, carter_h
from .rooms import RoomOracle, attach_rooms, min_rooms


class _Rows:
    def __init__(self):
        self.r, self.c, self.v, self.lb, self.ub = [], [], [], [], []

    def add(self, cols, vals, lb, ub):
        k = len(self.lb)
        self.r += [k] * len(cols); self.c += list(cols); self.v += list(vals)
        self.lb.append(lb); self.ub.append(ub)

    def constraint(self, n):
        A = coo_matrix((self.v, (self.r, self.c)), shape=(len(self.lb), n)).tocsr()
        return LinearConstraint(A, np.array(self.lb, float), np.array(self.ub, float))


def _highs(c, integ, lb, ub, rows, n, tl, x0):
    """Solve with HiGHS directly (supports MIP warm start)."""
    A = coo_matrix((rows.v, (rows.r, rows.c)), shape=(len(rows.lb), n)).tocsc()
    inf = highspy.kHighsInf

    def fix(a):
        a = np.asarray(a, float).copy()
        a[np.isposinf(a)] = inf
        a[np.isneginf(a)] = -inf
        return a

    lp = highspy.HighsLp()
    lp.num_col_, lp.num_row_ = n, A.shape[0]
    lp.col_cost_ = np.asarray(c, float)
    lp.col_lower_, lp.col_upper_ = fix(lb), fix(ub)
    lp.row_lower_, lp.row_upper_ = fix(rows.lb), fix(rows.ub)
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_ = A.indptr
    lp.a_matrix_.index_ = A.indices
    lp.a_matrix_.value_ = A.data
    is_mip = bool(np.any(integ))
    if is_mip:
        lp.integrality_ = [highspy.HighsVarType.kInteger if v else highspy.HighsVarType.kContinuous
                           for v in integ]
    h = highspy.Highs()
    h.setOptionValue("output_flag", False)
    h.setOptionValue("time_limit", float(tl))
    h.setOptionValue("threads", 1)
    h.setOptionValue("random_seed", 0)
    h.passModel(lp)
    if x0 is not None:
        sol = highspy.HighsSolution()
        sol.col_value = list(map(float, x0))
        sol.value_valid = True
        h.setSolution(sol)
    h.run()
    info, st = h.getInfo(), h.getModelStatus()
    has = info.primal_solution_status == 2
    obj = info.objective_function_value if has else None
    return {"x": np.array(h.getSolution().col_value) if has else None,
            "status": 0 if st == highspy.HighsModelStatus.kOptimal else 1,
            "message": h.modelStatusToString(st), "obj": obj,
            "bound": info.mip_dual_bound if is_mip else obj,
            "gap": info.mip_gap if is_mip else 0.0}


def solve_milp(inst: Instance, time_limit: float = 120.0, max_rounds: int = 10,
               oracle: RoomOracle | None = None, relax: bool = False, start: dict | None = None):
    oracle = oracle or RoomOracle(inst)
    E, nT = inst.exams, inst.n_periods
    T = range(nT)
    t0 = time.perf_counter()
    xi = {(e, t): a * nT + t for a, e in enumerate(E) for t in T}
    nx = len(xi)
    rows = _Rows()
    for e in E:
        rows.add([xi[e, t] for t in T], [1] * nT, 1, 1)
    for c in inst.cliques():
        for t in T:
            rows.add([xi[e, t] for e in c], [1] * len(c), -np.inf, 1)
    n_labs = len(LABS & set(inst.rooms))
    seats = sum(inst.rooms.values())
    mr = {e: min_rooms(inst, e) for e in E}
    lab = [e for e in E if inst.lab_only[e]]
    for t in T:
        rows.add([xi[e, t] for e in E], [mr[e] for e in E], -np.inf, len(inst.rooms))
        rows.add([xi[e, t] for e in lab], [mr[e] for e in lab], -np.inf, n_labs)
        rows.add([xi[e, t] for e in E], [inst.n[e] for e in E], -np.inf, seats)
    cost = [0.0] * nx
    zdef = []
    nz = nx
    for (i, j), k in inst.K.items():
        for t in T:
            for d in range(1, 6):
                nbr = [s for s in (t - d, t + d) if 0 <= s < nT]
                if not nbr:
                    continue
                cols = [xi[i, t]] + [xi[j, s] for s in nbr] + [nz]
                rows.add(cols, [1] * (len(cols) - 1) + [-1], -np.inf, 1)
                zdef.append(cols[:-1])
                cost.append(k * carter_h(d))
                nz += 1
    c = np.array(cost)
    integ = np.zeros(nz)
    if not relax:
        integ[:nx] = 1
    ub = np.concatenate([np.ones(nx), np.full(nz - nx, np.inf)])
    bounds = Bounds(np.zeros(nz), ub)
    info = {"build_time": time.perf_counter() - t0, "rounds": 0, "cuts": 0,
            "n_vars": nz, "n_bin": nx, "n_cons": len(rows.lb), "bound": None}
    sched = None
    for rnd in range(max_rounds):
        remaining = time_limit - (time.perf_counter() - t0)
        if remaining <= 1:
            break
        x0 = None
        if start is not None and not relax:
            x0 = np.zeros(nz)
            for e, (t, _) in start.items():
                x0[xi[e, t]] = 1.0
            for q, cols in enumerate(zdef):
                x0[nx + q] = max(0.0, x0[cols].sum() - 1.0)
        res = _highs(c, integ, bounds.lb, bounds.ub, rows, nz, remaining, x0)
        info["rounds"] = rnd + 1
        info["status"] = res["status"]
        info["message"] = res["message"]
        info["objective"] = res["obj"]
        info["bound"] = res["bound"]
        info["solver_gap"] = res["gap"]
        if relax or res["x"] is None:
            break
        X = res["x"][:nx].reshape(len(E), nT)
        per = {e: int(np.argmax(X[a])) for a, e in enumerate(E)}
        by_t: dict[int, list[str]] = {}
        for e, t in per.items():
            by_t.setdefault(t, []).append(e)
        bad = [es for es in by_t.values() if oracle(es) is None]
        if not bad:
            sched = attach_rooms(inst, per, oracle)
            break
        for es in bad:  # no-good: this exam set may not share any period
            for t in T:
                rows.add([xi[e, t] for e in es], [1] * len(es), -np.inf, len(es) - 1)
            info["cuts"] += 1
    info["optimal"] = sched is not None and info.get("status") == 0
    info["time"] = time.perf_counter() - t0
    return sched, info
