"""DSATUR-style constructive heuristic with exact per-period room check."""
from __future__ import annotations

from .data import Instance, carter_h
from .rooms import RoomOracle, attach_rooms


def weights(inst: Instance) -> dict[str, dict[str, int]]:
    w = {e: {} for e in inst.exams}
    for (i, j), k in inst.K.items():
        w[i][j] = k
        w[j][i] = k
    return w


def contrib(w, per, e, t) -> int:
    """Proximity penalty between exam e (placed at t) and its already-placed neighbours."""
    return sum(k * carter_h(abs(t - per[j])) for j, k in w[e].items() if j in per and j != e)


def greedy(inst: Instance, oracle: RoomOracle | None = None):
    oracle = oracle or RoomOracle(inst)
    w = weights(inst)
    idx = {e: i for i, e in enumerate(inst.exams)}
    per: dict[str, int] = {}
    by_t: dict[int, list[str]] = {t: [] for t in range(inst.n_periods)}
    while len(per) < len(inst.exams):
        un = [e for e in inst.exams if e not in per]
        e = max(un, key=lambda x: (len({per[j] for j in w[x] if j in per}), len(w[x]),
                                   inst.n[x], -idx[x]))
        used = {per[j] for j in w[e] if j in per}
        cands = sorted((t for t in range(inst.n_periods) if t not in used),
                       key=lambda t: (contrib(w, per, e, t), t))
        for t in cands:
            if oracle(by_t[t] + [e]) is not None:
                per[e] = t
                by_t[t].append(e)
                break
        else:
            return None  # greedy failure (not a proof of infeasibility)
    return attach_rooms(inst, per, oracle)
