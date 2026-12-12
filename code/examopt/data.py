"""Instance definition for the Akdeniz CSE Fall 2026 final-exam problem.

All parameters come from docs/CSE-TR (1).xlsx and the confirmed assumptions in
wiki/project/akdeniz-exam-catalog.md (n_e=100, d_e=60 min, 36 periods).
"""
from __future__ import annotations

import itertools
from dataclasses import dataclass, field

import numpy as np

DAYS = ["2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-25",
        "2026-12-28", "2026-12-29", "2026-12-30", "2026-12-31"]
SLOTS = ["09:00", "10:30", "13:30", "15:30"]
SLOTS_FRI = ["09:00", "10:30", "14:30", "15:30"]

ROOMS = {"D206": 45, "D205": 45, "Ylab1": 45, "Ylab2": 45, "Amfi4": 40,
         "Cad": 45, "Amfi3": 40, "BB04": 45, "BZ01": 45, "C208": 45,
         "EnfLab3": 45, "EnfLab1": 45}
LABS = {"Ylab1", "Ylab2", "Cad", "EnfLab3", "EnfLab1"}
ROOM_ALIASES = {"Enformatik Lab 3": "EnfLab3", "Enformatik Lab 1": "EnfLab1"}

# (code, year, elective, lab_only)
COURSES = [
    ("MAT 151", 1, False, False), ("FİZ 175", 1, False, False),
    ("FİZ 173", 1, False, False), ("CSE 181", 1, False, False),
    ("CSE 105", 1, False, False), ("CSE 101T", 1, False, True),
    ("CSE 101L", 1, False, True),
    ("CSE 221", 2, False, False), ("CSE 201", 2, False, True),
    ("CSE 213", 2, False, False), ("CSE 203", 2, False, False),
    ("CSE 211", 2, False, False),
    ("CSE 351", 3, True, False), ("CSE 381", 3, True, True),
    ("CSE 377", 3, True, False), ("CSE 301", 3, False, False),
    ("CSE 303", 3, False, False), ("CSE 321", 3, False, False),
    ("CSE 341", 3, True, True),
    ("CSE 435", 4, False, False), ("CSE 481", 4, False, False),
    ("CSE 413", 4, True, False), ("CSE 483", 4, False, True),
    ("CSE 427", 4, True, False), ("CSE 409", 4, True, False),
    ("CSE 425", 4, True, False), ("CSE 445", 4, True, True),
    ("CSE 415", 4, True, True), ("CSE 439", 4, True, False),
    ("CSE 433", 4, True, False),
]
COHORT = 100          # students per year level (user-confirmed)
N_STUDENTS = 4 * COHORT


def carter_h(delta: int) -> int:
    """Carter proximity weight for period-index distance delta >= 1."""
    return 2 ** (5 - delta) if 1 <= delta <= 5 else 0


@dataclass
class Instance:
    exams: list[str]
    year: dict[str, int]
    elective: dict[str, bool]
    lab_only: dict[str, bool]
    n: dict[str, int]
    K: dict[tuple[str, str], int]          # shared students, key (i, j) with i < j in exam order
    rooms: dict[str, int] = field(default_factory=lambda: dict(ROOMS))
    n_periods: int = len(DAYS) * len(SLOTS)
    rho: float = 0.0
    seed: int = 0

    def day(self, t: int) -> int:
        return t // len(SLOTS)

    def period_label(self, t: int) -> str:
        d = self.day(t)
        slots = SLOTS_FRI if d == 4 else SLOTS
        return f"{DAYS[d]} {slots[t % len(SLOTS)]}"

    def allowed_rooms(self, e: str) -> list[str]:
        return [r for r in self.rooms if (not self.lab_only[e] or r in LABS)]

    def neighbors(self) -> dict[str, set[str]]:
        nb = {e: set() for e in self.exams}
        for i, j in self.K:
            nb[i].add(j)
            nb[j].add(i)
        return nb

    def cliques(self) -> list[list[str]]:
        """Rule cliques (year levels + elective pool) plus every retake edge as a 2-clique."""
        cl = [[e for e in self.exams if self.year[e] == y] for y in (1, 2, 3, 4)]
        cl.append([e for e in self.exams if self.elective[e]])
        covered = set()
        for c in cl:
            covered |= {pair(self.exams, a, b) for a, b in itertools.combinations(c, 2)}
        cl += [list(p) for p in self.K if p not in covered]
        return cl


def pair(order: list[str], a: str, b: str) -> tuple[str, str]:
    return (a, b) if order.index(a) < order.index(b) else (b, a)


def build_instance(rho: float = 0.0, seed: int = 0) -> Instance:
    """Build the instance. rho = share of each cohort retaking courses of the year below."""
    exams = [c[0] for c in COURSES]
    year = {c[0]: c[1] for c in COURSES}
    elective = {c[0]: c[2] for c in COURSES}
    lab_only = {c[0]: c[3] for c in COURSES}
    n = {e: COHORT for e in exams}
    K: dict[tuple[str, str], int] = {}
    for a, b in itertools.combinations(exams, 2):
        if year[a] == year[b] or (elective[a] and elective[b]):
            K[(a, b)] = COHORT  # rule-based conflict, cohort-level weight (assumption)
    rng = np.random.default_rng(seed)
    if rho > 0:
        for y in (2, 3, 4):
            lower = [e for e in exams if year[e] == y - 1 and not elective[e]]
            own = [e for e in exams if year[e] == y and not elective[e]]
            n_ret = int(round(rho * COHORT))
            for _ in range(n_ret):
                k = int(rng.integers(1, 3))  # each retaker repeats 1-2 lower courses
                for l in rng.choice(lower, size=min(k, len(lower)), replace=False):
                    l = str(l)
                    n[l] += 1
                    for o in own:
                        p = pair(exams, l, o)
                        K[p] = K.get(p, 0) + 1
    return Instance(exams, year, elective, lab_only, n, K, rho=rho, seed=seed)


def period_of(date: str, time: str) -> int:
    d = DAYS.index(date)
    slots = SLOTS_FRI if d == 4 else SLOTS
    return d * len(SLOTS) + slots.index(time)


def load_draft(path: str) -> dict[str, tuple[int, list[str]]]:
    """Parse the institutional draft schedule into {exam: (period, rooms)}."""
    import pandas as pd
    df = pd.read_excel(path, header=5)
    out = {}
    for _, row in df.iterrows():
        code = row.get("Ders kodu")
        if not isinstance(code, str):
            continue
        date = pd.Timestamp(row["Tarih"]).strftime("%Y-%m-%d")
        time = str(row["Başlangıç"])[:5]
        rooms = [ROOM_ALIASES.get(r.strip(), r.strip()) for r in str(row["Sınav yeri"]).split(",")]
        out[code.strip()] = (period_of(date, time), rooms)
    return out
