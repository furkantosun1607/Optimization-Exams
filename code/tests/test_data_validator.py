from pathlib import Path

import pytest

from examopt.data import build_instance, carter_h, load_draft, period_of
from examopt.validator import validate

DRAFT = Path(__file__).resolve().parents[2] / "docs" / "CSE-TR (1).xlsx"


def test_carter_weights():
    assert [carter_h(d) for d in range(0, 7)] == [0, 16, 8, 4, 2, 1, 0]


def test_graph_matches_catalog():
    inst = build_instance(0.0)
    assert len(inst.exams) == 30 and inst.n_periods == 36
    assert len(inst.K) == 139
    assert max(len(c) for c in inst.cliques()) == 12
    assert sum(inst.rooms.values()) == 530


def test_retake_adds_edges_deterministically():
    a, b = build_instance(0.1, seed=3), build_instance(0.1, seed=3)
    assert a.K == b.K and len(a.K) > 139


def test_friday_period_mapping():
    assert period_of("2026-12-25", "14:30") == 4 * 4 + 2


def _toy_feasible(inst):
    # one exam per period, three 45-seat rooms (labs for lab-only exams)
    s = {}
    for t, e in enumerate(inst.exams):
        s[e] = (t, ["Ylab1", "Ylab2", "Cad"] if inst.lab_only[e] else ["D205", "D206", "BB04"])
    return s


def test_feasible_and_score_symmetry():
    inst = build_instance(0.0)
    s = _toy_feasible(inst)
    r = validate(inst, s)
    assert r["is_feasible"], r["hard_violations"]
    assert r["score"]["M"] == 90 and r["score"]["W"] == 30 * 135 - 3000
    # swapping two exams' periods keeps pair contributions symmetric
    e0, e1 = inst.exams[0], inst.exams[1]
    s2 = dict(s); s2[e0], s2[e1] = (s[e1][0], s[e0][1]), (s[e0][0], s[e1][1])
    assert validate(inst, s2)["is_feasible"]


def test_detects_conflict_capacity_lab_and_clash():
    inst = build_instance(0.0)
    s = _toy_feasible(inst)
    s["CSE 409"] = (s["CSE 341"][0], ["C208", "BZ01", "EnfLab1"])
    s["MAT 151"] = (s["MAT 151"][0], ["D205", "D206"])
    s["CSE 101T"] = (s["CSE 101T"][0], ["D205", "D206", "BB04"])
    kinds = {v[0] for v in validate(inst, s)["hard_violations"]}
    assert {"CONFLICT", "CAPACITY", "ROOM_NOT_ALLOWED"} <= kinds
    s = _toy_feasible(inst); s.pop("CSE 413")
    assert not validate(inst, s)["is_feasible"]


@pytest.mark.skipif(not DRAFT.exists(), reason="raw draft not present")
def test_draft_baseline_has_known_elective_conflict():
    inst = build_instance(0.0)
    draft = load_draft(str(DRAFT))
    assert len(draft) == 30
    v = validate(inst, draft)["hard_violations"]
    assert ("CONFLICT", "CSE 341", "CSE 409", period_of("2026-12-28", "10:30")) in v
