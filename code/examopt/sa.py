"""Simulated annealing over feasible timetables (move + swap, exact room repair)."""
from __future__ import annotations

import math
import time

import numpy as np

from .data import Instance, carter_h
from .greedy import weights
from .rooms import RoomOracle, attach_rooms


def _total(inst, per):
    return sum(k * carter_h(abs(per[i] - per[j])) for (i, j), k in inst.K.items())


def simulated_annealing(inst: Instance, start: dict, iters: int = 20000, seed: int = 0,
                        p0: float = 0.5, end_ratio: float = 1e-3,
                        oracle: RoomOracle | None = None, move_prob: float = 0.5):
    oracle = oracle or RoomOracle(inst)
    rng = np.random.default_rng(seed)
    w = weights(inst)
    E = inst.exams
    per = {e: start[e][0] for e in E}
    by_t = {t: set() for t in range(inst.n_periods)}
    for e, t in per.items():
        by_t[t].add(e)

    def local(es):
        s = 0
        for e in es:
            s += sum(k * carter_h(abs(per[e] - per[j])) for j, k in w[e].items())
        if len(es) == 2 and es[1] in w[es[0]]:
            s -= w[es[0]][es[1]] * carter_h(abs(per[es[0]] - per[es[1]]))
        return s

    def propose():
        """Return (moved exams, new periods) for a feasible neighbour, or None."""
        if rng.random() < move_prob:
            e = E[rng.integers(len(E))]
            t = int(rng.integers(inst.n_periods))
            if t == per[e] or any(per[j] == t for j in w[e]):
                return None
            if oracle(by_t[t] | {e}) is None:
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

    def delta(es, ts):
        old = [per[e] for e in es]
        before = local(es)
        apply(es, ts)
        after = local(es)
        apply(es, old)
        return after - before

    # temperature calibration from pilot positive deltas (counted in the run time)
    t0 = time.perf_counter()
    pos = []
    for _ in range(500):
        p = propose()
        if p:
            d = delta(*p)
            if d > 0:
                pos.append(d)
    tau0 = -float(np.median(pos)) / math.log(p0) if pos else 1.0
    alpha = end_ratio ** (1.0 / iters)
    tau = tau0
    cur = _total(inst, per)
    best, best_per = cur, dict(per)
    hist = [(0, time.perf_counter() - t0, best)]
    stats = {"proposed": 0, "infeasible": 0, "accepted": 0}
    for it in range(1, iters + 1):
        p = propose()
        stats["proposed"] += 1
        if p is None:
            stats["infeasible"] += 1
        else:
            d = delta(*p)
            if d <= 0 or rng.random() < math.exp(-d / tau):
                apply(*p)
                cur += d
                stats["accepted"] += 1
                if cur < best:
                    best, best_per = cur, dict(per)
                    hist.append((it, time.perf_counter() - t0, best))
        tau *= alpha
    assert cur == _total(inst, per), "delta evaluation drifted from full score"
    sched = attach_rooms(inst, best_per, oracle)
    stats.update(tau0=tau0, best_P=best, time=time.perf_counter() - t0, history=hist)
    return sched, stats
