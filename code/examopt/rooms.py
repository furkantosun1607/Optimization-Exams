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


def _types(inst: Instance):
    """Group interchangeable rooms by (capacity, is_lab)."""
    g: dict[tuple[int, bool], list[str]] = {}
    for r in sorted(inst.rooms):
        g.setdefault((inst.rooms[r], r in LABS), []).append(r)
    keys = sorted(g)
    return keys, [g[k] for k in keys]


def _count_options(inst: Instance, e: str, keys, avail) -> list[tuple[int, tuple[int, ...]]]:
    """Minimal room-count vectors per type covering n_e (exact, independent of names)."""
    ranges = [range(a + 1) if (k[1] or not inst.lab_only[e]) else range(1) for k, a in zip(keys, avail)]
    opts = []
    for v in itertools.product(*ranges):
        cap = sum(c * k[0] for c, k in zip(v, keys))
        if cap >= inst.n[e] and all(cap - k[0] < inst.n[e] for c, k in zip(v, keys) if c):
            opts.append((cap, v))
    opts.sort()
    return opts


def assign_rooms(inst: Instance, exams: list[str]) -> dict[str, list[str]] | None:
    """Return {exam: rooms} minimising total reserved capacity, or None if infeasible.

    Exact dynamic programme over remaining room counts per type.
    """
    exams = sorted(exams, key=lambda e: (not inst.lab_only[e], -inst.n[e], e))
    keys, names = _types(inst)
    full = tuple(len(n) for n in names)
    memo: dict = {}

    def dp(i: int, avail: tuple) -> tuple[float, tuple]:
        if i == len(exams):
            return 0, ()
        key = (i, avail)
        if key not in memo:
            best: tuple[float, tuple] = (float("inf"), ())
            for cap, v in _count_options(inst, exams[i], keys, avail):
                if cap + sum(inst.n[e] for e in exams[i + 1:]) >= best[0]:
                    break
                rest, ch = dp(i + 1, tuple(a - c for a, c in zip(avail, v)))
                if cap + rest < best[0]:
                    best = (cap + rest, (v,) + ch)
            memo[key] = best
        return memo[key]

    cost, choice = dp(0, full)
    if cost == float("inf"):
        return None
    pools = [list(n) for n in names]
    out = {}
    for e, v in zip(exams, choice):
        out[e] = [pools[k].pop(0) for k, c in enumerate(v) for _ in range(c)]
    return out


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
