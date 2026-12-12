import pytest

from examopt.data import build_instance
from examopt.greedy import greedy
from examopt.milp import solve_milp
from examopt.rooms import RoomOracle, assign_rooms
from examopt.sa import simulated_annealing
from examopt.validator import validate


def test_room_assignment_limits():
    inst = build_instance(0.0)
    normal = [e for e in inst.exams if not inst.lab_only[e]]
    labs = [e for e in inst.exams if inst.lab_only[e]]
    a = assign_rooms(inst, normal[:4])
    assert a is not None and all(sum(inst.rooms[r] for r in a[e]) >= 100 for e in a)
    assert len({r for rs in a.values() for r in rs}) == sum(len(rs) for rs in a.values())
    assert assign_rooms(inst, normal[:5]) is None      # 5 x 3 rooms > 12 rooms
    assert assign_rooms(inst, labs[:2]) is None        # 2 x 3 labs > 5 labs
    assert assign_rooms(inst, labs[:1] + normal[:3]) is not None


@pytest.mark.parametrize("rho", [0.0, 0.1, 0.2])
def test_greedy_feasible(rho):
    inst = build_instance(rho, seed=1)
    s = greedy(inst)
    assert s is not None
    r = validate(inst, s)
    assert r["is_feasible"], r["hard_violations"]


def test_sa_feasible_improves_and_deterministic():
    inst = build_instance(0.1, seed=2)
    start = greedy(inst)
    p0 = validate(inst, start)["score"]["P"]
    s1, st1 = simulated_annealing(inst, start, iters=800, seed=7)
    s2, st2 = simulated_annealing(inst, start, iters=800, seed=7)
    r = validate(inst, s1)
    assert r["is_feasible"], r["hard_violations"]
    assert r["score"]["P"] == st1["best_P"] <= p0
    assert st1["best_P"] == st2["best_P"]
    hist = [h[2] for h in st1["history"]]
    assert hist == sorted(hist, reverse=True)


def test_milp_feasible_and_bounded():
    inst = build_instance(0.0)
    s, info = solve_milp(inst, time_limit=40, start=greedy(inst))
    assert s is not None, info
    r = validate(inst, s)
    assert r["is_feasible"], r["hard_violations"]
    assert abs(r["score"]["P"] - info["objective"]) < 1e-6
    if info.get("bound") is not None:
        assert info["bound"] <= info["objective"] + 1e-6


def test_lp_relaxation_is_lower_bound():
    inst = build_instance(0.0)
    _, lp = solve_milp(inst, time_limit=30, relax=True)
    _, ip = solve_milp(inst, time_limit=40, start=greedy(inst))
    assert lp["objective"] is not None and ip["objective"] is not None
    assert lp["objective"] <= ip["objective"] + 1e-6
