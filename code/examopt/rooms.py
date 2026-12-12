"""Exact per-period room assignment (minimises reserved seats, hence empty seats W)."""
from __future__ import annotations

import itertools

from .data import LABS, Instance


def min_rooms(inst: Instance, e: str) -> int:
    caps = sorted((inst.rooms[r] for r in inst.allowed_rooms(e)), reverse=True)
    s = 0
    for k, c in enumerate(caps, 1):
        s += c
        if s >= inst.n[e]:
            return k
    return len(caps) + 1  # cannot be seated at all


def _options(inst: Instance, e: str, free: frozenset) -> list[tuple[int, tuple[str, ...]]]:
    allowed = [r for r in inst.allowed_rooms(e) if r in free]
    opts = []
    for k in range(1, min(len(allowed), 5) + 1):
        for c in itertools.combinations(allowed, k):
            cap = sum(inst.rooms[r] for r in c)
            # keep only minimal covers (dropping any room breaks capacity)
            if cap >= inst.n[e] and all(cap - inst.rooms[r] < inst.n[e] for r in c):
                opts.append((cap, c))
    opts.sort()
    return opts


def assign_rooms(inst: Instance, exams: list[str]) -> dict[str, list[str]] | None:
    """Return {exam: rooms} minimising total reserved capacity, or None if infeasible."""
    exams = sorted(exams, key=lambda e: (not inst.lab_only[e], -inst.n[e], e))
    best: list = [None, float("inf")]
    need = [inst.n[e] for e in exams]

    def dfs(i: int, free: frozenset, acc: dict, cost: int) -> None:
        if cost + sum(need[i:]) >= best[1]:
            return
        if i == len(exams):
            best[0], best[1] = {k: list(v) for k, v in acc.items()}, cost
            return
        e = exams[i]
        for cap, c in _options(inst, e, free):
            acc[e] = c
            dfs(i + 1, free - set(c), acc, cost + cap)
            del acc[e]

    dfs(0, frozenset(inst.rooms), {}, 0)
    return best[0]


class RoomOracle:
    """Memoised room-feasibility oracle keyed by the set of exams sharing a period."""

    def __init__(self, inst: Instance):
        self.inst = inst
        self.cache: dict[frozenset, dict | None] = {}
        self.calls = 0

    def __call__(self, exams) -> dict[str, list[str]] | None:
        key = frozenset(exams)
        if key not in self.cache:
            self.calls += 1
            inst = self.inst
            if (sum(min_rooms(inst, e) for e in key) > len(inst.rooms)
                    or sum(min_rooms(inst, e) for e in key if inst.lab_only[e])
                    > len(LABS & set(inst.rooms))):
                self.cache[key] = None
            else:
                self.cache[key] = assign_rooms(inst, list(key))
        return self.cache[key]


def attach_rooms(inst: Instance, per: dict[str, int], oracle: RoomOracle):
    """Turn an exam->period map into a full schedule; None if some period is room-infeasible."""
    by_t: dict[int, list[str]] = {}
    for e, t in per.items():
        by_t.setdefault(t, []).append(e)
    sched = {}
    for t, es in by_t.items():
        a = oracle(es)
        if a is None:
            return None
        for e in es:
            sched[e] = (t, a[e])
    return sched
