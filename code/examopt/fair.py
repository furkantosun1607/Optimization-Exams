"""Fairness-aware SA: minimise f = lam * max_y P_y + P over feasible timetables.

P_y is the proximity penalty of pairs whose two exams belong to year y
(raw units; divide by the cohort size 100 for per-student values).
"""
from __future__ import annotations

import math

import numpy as np

from .data import Instance, carter_h
from .greedy import weights
from .rooms import RoomOracle, attach_rooms


def cohort_penalties(inst: Instance, per: dict[str, int]) -> tuple[int, list[int]]:
    total, py = 0, [0, 0, 0, 0]
    for (i, j), k in inst.K.items():
        c = k * carter_h(abs(per[i] - per[j]))
        total += c
        if inst.year[i] == inst.year[j]:
            py[inst.year[i] - 1] += c
    return total, py


def cohort_decomposition(inst: Instance, per: dict[str, int]) -> tuple[list[int], int]:
    """Split P into same-year parts P_1..P_4 and the cross-year part P_X (raw units).

    P_X collects pairs of different years: cross-year elective-pool pairs (years 3-4)
    and retake pairs. P = sum(P_y) + P_X exactly.
    """
    py, px = [0, 0, 0, 0], 0
    for (i, j), k in inst.K.items():
        c = k * carter_h(abs(per[i] - per[j]))
        if inst.year[i] == inst.year[j]:
            py[inst.year[i] - 1] += c
        else:
            px += c
    return py, px


def cohort_lower_bound(n: int, n_periods: int) -> int:
    """Min of sum_k h(g_k) over gaps g_1..g_{n-1} >= 1 with sum g <= n_periods-1 (per student).

    Valid lower bound on a cohort's per-student penalty when all of its n exams are pairwise
    shared by every member: P_y >= sum of consecutive-pair terms, all other terms are >= 0.
    """
    INF = float("inf")
    best = [[INF] * n_periods for _ in range(n)]  # best[k][s]: k gaps using span s
    best[0][0] = 0
    for k in range(1, n):
        for s in range(n_periods):
            for g in range(1, s + 1):
                if best[k - 1][s - g] < INF:
                    best[k][s] = min(best[k][s], best[k - 1][s - g] + carter_h(g))
    return int(min(best[n - 1]))


def objective(inst, per, lam):
    P, py = cohort_penalties(inst, per)
    return lam * max(py) + P, P, py


def fair_sa(inst: Instance, start: dict, lam: float, iters: int = 20000, seed: int = 0,
            p0: float = 0.5, end_ratio: float = 1e-3, oracle: RoomOracle | None = None):
    oracle = oracle or RoomOracle(inst)
    rng = np.random.default_rng(seed)
    w = weights(inst)
    E = inst.exams
    per = {e: start[e][0] for e in E}
    by_t = {t: set() for t in range(inst.n_periods)}
    for e, t in per.items():
        by_t[t].add(e)

    def propose():
        if rng.random() < 0.5:
            e = E[rng.integers(len(E))]
            t = int(rng.integers(inst.n_periods))
            if t == per[e] or any(per[j] == t for j in w[e]) or oracle(by_t[t] | {e}) is None:
                return None
            return [e], [t]
        a, b = E[rng.integers(len(E))], E[rng.integers(len(E))]
        ta, tb = per[a], per[b]
        if ta == tb:
            return None
        if any(per[j] == tb for j in w[a] if j != b) or any(per[j] == ta for j in w[b] if j != a):
            return None
        if oracle((by_t[ta] - {a}) | {b}) is None or oracle((by_t[tb] - {b}) | {a}) is None:
            return None
        return [a, b], [tb, ta]

    def apply(es, ts):
        for e, t in zip(es, ts):
            by_t[per[e]].discard(e)
            per[e] = t
            by_t[t].add(e)

    cur = objective(inst, per, lam)[0]
    pos = []
    for _ in range(300):
        p = propose()
        if p:
            old = [per[e] for e in p[0]]
            apply(*p); d = objective(inst, per, lam)[0] - cur; apply(p[0], old)
            if d > 0:
                pos.append(d)
    tau = -float(np.median(pos)) / math.log(p0) if pos else 1.0
    alpha = end_ratio ** (1.0 / iters)
    best, best_per = cur, dict(per)
    for _ in range(iters):
        p = propose()
        if p is not None:
            old = [per[e] for e in p[0]]
            apply(*p)
            new = objective(inst, per, lam)[0]
            d = new - cur
            if d <= 0 or rng.random() < math.exp(-d / tau):
                cur = new
                if cur < best:
                    best, best_per = cur, dict(per)
            else:
                apply(p[0], old)
        tau *= alpha
    f, P, py = objective(inst, best_per, lam)
    assert f == best
    return attach_rooms(inst, best_per, oracle), {"f": f, "P": P, "P_y": py}
