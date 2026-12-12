"""Extra experiments for the paper (rho = 0 instance unless noted).

    python run_extra.py   -> results/extra_*.csv, results/best_schedule.json
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import pandas as pd

from examopt.data import build_instance
from examopt.greedy import greedy
from examopt.milp import solve_milp
from examopt.rooms import RoomOracle
from examopt.sa import simulated_annealing
from examopt.validator import validate

OUT = Path(__file__).resolve().parent / "results"
OUT.mkdir(exist_ok=True)
SEEDS = range(10)


def sa_run(inst, g, orc, **kw):
    t = time.perf_counter()
    s, st = simulated_annealing(inst, g, oracle=orc, **kw)
    v = validate(inst, s)
    assert v["is_feasible"], v["hard_violations"]
    return s, {**v["score"], "time": time.perf_counter() - t,
               "acc_rate": st["accepted"] / st["proposed"],
               "infeas_rate": st["infeasible"] / st["proposed"], "tau0": st["tau0"]}


def main():
    inst = build_instance(0.0)
    orc = RoomOracle(inst)
    g = greedy(inst, orc)
    rows, best = [], (None, float("inf"))
    # E1: iteration budget
    for it in (1000, 5000, 20000, 50000):
        for sd in SEEDS:
            s, r = sa_run(inst, g, orc, iters=it, seed=sd)
            rows.append({"exp": "budget", "value": it, "seed": sd, **r})
            if r["P"] < best[1]:
                best = (s, r["P"])
        print("budget", it, flush=True)
    # E2: initial acceptance probability
    for p0 in (0.2, 0.5, 0.8):
        for sd in SEEDS:
            _, r = sa_run(inst, g, orc, iters=20000, seed=sd, p0=p0)
            rows.append({"exp": "p0", "value": p0, "seed": sd, **r})
        print("p0", p0, flush=True)
    # E3: neighbourhood ablation
    for name, mp in (("move", 1.0), ("swap", 0.0), ("move+swap", 0.5)):
        for sd in SEEDS:
            _, r = sa_run(inst, g, orc, iters=20000, seed=sd, move_prob=mp)
            rows.append({"exp": "nbhd", "value": name, "seed": sd, **r})
        print("nbhd", name, flush=True)
    pd.DataFrame(rows).to_csv(OUT / "extra_sa.csv", index=False)
    s = best[0]
    json.dump({e: [t, rs] for e, (t, rs) in s.items()},
              open(OUT / "best_schedule.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # E4: MILP time scaling (warm start = greedy)
    mrows = []
    for tl in (30, 60, 120, 240):
        _, info = solve_milp(inst, time_limit=tl, start=g, oracle=orc)
        mrows.append({"time_limit": tl, "P": info["objective"], "bound": info["bound"],
                      "time": info["time"], "status": info["message"]})
        print("milp", tl, info["objective"], info["bound"], flush=True)
    pd.DataFrame(mrows).to_csv(OUT / "extra_milp.csv", index=False)
    print("done")


if __name__ == "__main__":
    main()
