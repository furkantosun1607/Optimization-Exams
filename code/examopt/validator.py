"""Independent feasibility checker and scorer. Uses only the raw instance rules."""
from __future__ import annotations

from collections import defaultdict

from .data import Instance, carter_h

Schedule = dict[str, tuple[int, list[str]]]


def validate(inst: Instance, sched: Schedule) -> dict:
    v = []
    for e in inst.exams:
        if e not in sched:
            v.append(("MISSING", e))
    for e, (t, rooms) in sched.items():
        if e not in inst.n:
            v.append(("UNKNOWN_EXAM", e)); continue
        if not (0 <= t < inst.n_periods):
            v.append(("BAD_PERIOD", e, t))
        if len(set(rooms)) != len(rooms):
            v.append(("DUP_ROOM", e))
        for r in rooms:
            if r not in inst.rooms:
                v.append(("UNKNOWN_ROOM", e, r))
            elif inst.lab_only[e] and r not in inst.allowed_rooms(e):
                v.append(("ROOM_NOT_ALLOWED", e, r))
        cap = sum(inst.rooms.get(r, 0) for r in set(rooms))
        if cap < inst.n[e]:
            v.append(("CAPACITY", e, cap, inst.n[e]))
    for (i, j) in inst.K:
        if i in sched and j in sched and sched[i][0] == sched[j][0]:
            v.append(("CONFLICT", i, j, sched[i][0]))
    use = defaultdict(list)
    for e, (t, rooms) in sched.items():
        for r in set(rooms):
            use[(r, t)].append(e)
    for (r, t), es in use.items():
        if len(es) > 1:
            v.append(("ROOM_CLASH", r, t, tuple(sorted(es))))
    complete = all(e in sched for e in inst.exams)
    return {"is_complete": complete, "is_feasible": complete and not v,
            "hard_violations": v, "score": score(inst, sched)}


def score(inst: Instance, sched: Schedule) -> dict:
    P = 0
    same_day = 0
    for (i, j), k in inst.K.items():
        if i in sched and j in sched:
            ti, tj = sched[i][0], sched[j][0]
            d = abs(ti - tj)
            if d >= 1:
                P += k * carter_h(d)
                if inst.day(ti) == inst.day(tj):
                    same_day += k
    M = sum(len(set(r)) for _, r in sched.values())
    seats = sum(inst.rooms.get(x, 0) for _, r in sched.values() for x in set(r))
    W = seats - sum(inst.n[e] for e in sched if e in inst.n)
    return {"P": P, "P_norm": P / 400, "same_day_pairs": same_day, "M": M, "W": W}
