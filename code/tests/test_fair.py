from examopt.data import build_instance
import itertools

from examopt.data import carter_h
from examopt.fair import cohort_lower_bound, cohort_penalties, fair_sa


def test_lower_bound_matches_brute_force_small():
    for n, T in ((3, 8), (4, 10), (5, 12)):
        brute = min(sum(carter_h(abs(a - b)) for a, b in itertools.combinations(c, 2))
                    for c in itertools.combinations(range(T), n))
        assert cohort_lower_bound(n, T) <= brute


def test_decomposition_sums_to_P():
    from examopt.data import build_instance
    from examopt.fair import cohort_decomposition
    from examopt.greedy import greedy
    from examopt.validator import validate
    for rho in (0.0, 0.2):
        inst = build_instance(rho, seed=1)
        g = greedy(inst)
        py, px = cohort_decomposition(inst, {e: t for e, (t, _) in g.items()})
        assert sum(py) + px == validate(inst, g)["score"]["P"]
        assert px >= 0


def test_year4_bound_is_30():
    assert cohort_lower_bound(11, 36) == 30
from examopt.greedy import greedy
from examopt.validator import validate


def test_cohort_penalties_sum_to_validator_P():
    inst = build_instance(0.0)
    g = greedy(inst)
    P, py = cohort_penalties(inst, {e: t for e, (t, _) in g.items()})
    assert P == validate(inst, g)["score"]["P"]
    assert sum(py) <= P


def test_fair_sa_feasible_and_consistent():
    inst = build_instance(0.0)
    g = greedy(inst)
    s, st = fair_sa(inst, g, lam=16, iters=1500, seed=1)
    r = validate(inst, s)
    assert r["is_feasible"], r["hard_violations"]
    assert r["score"]["P"] == st["P"]
    P, py = cohort_penalties(inst, {e: t for e, (t, _) in s.items()})
    assert py == st["P_y"] and st["f"] == 16 * max(py) + P
