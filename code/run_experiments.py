"""Reproduce every result in the paper.

    python run_experiments.py            # full run (results/ + paper figures/tables)
    python run_experiments.py --quick    # smoke run, short budgets
"""
from __future__ import annotations

import argparse
import json
import platform
import time
from pathlib import Path

import numpy as np
import pandas as pd

from examopt.data import build_instance, load_draft
from examopt.greedy import greedy
from examopt.milp import solve_milp
from examopt.rooms import RoomOracle
from examopt.sa import simulated_annealing
from examopt.validator import validate

ROOT = Path(__file__).resolve().parent
DRAFT = ROOT.parent / "docs" / "CSE-TR (1).xlsx"


def row(inst, method, seed, sched, t, extra=None):
    r = {"rho": inst.rho, "inst_seed": inst.seed, "method": method, "seed": seed,
         "time": t, "n_edges": len(inst.K)}
    if sched is None:
        r.update(feasible=False, n_viol=None, P=None, P_norm=None, same_day=None, M=None, W=None)
    else:
        v = validate(inst, sched)
        s = v["score"]
        r.update(feasible=v["is_feasible"], n_viol=len(v["hard_violations"]), P=s["P"],
                 P_norm=s["P_norm"], same_day=s["same_day_pairs"], M=s["M"], W=s["W"])
    r.update(extra or {})
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true")
    a = ap.parse_args()
    rhos = [0.0, 0.05, 0.10, 0.20]
    inst_seeds = [0] if a.quick else [0, 1, 2, 3, 4]
    sa_seeds = list(range(3 if a.quick else 10))
    sa_iters = 2000 if a.quick else 20000
    milp_tl = 20 if a.quick else 60
    out = ROOT / ("results_quick" if a.quick else "results")
    out.mkdir(exist_ok=True)
    rows, hist = [], []
    for rho in rhos:
        for s in (inst_seeds if rho > 0 else [0]):
            inst = build_instance(rho, seed=s)
            orc = RoomOracle(inst)
            print(f"rho={rho} seed={s} edges={len(inst.K)}", flush=True)
            if rho == 0 and DRAFT.exists():
                rows.append(row(inst, "Draft", 0, load_draft(str(DRAFT)), 0.0))
            t = time.perf_counter(); g = greedy(inst, orc); tg = time.perf_counter() - t
            rows.append(row(inst, "Greedy", 0, g, tg))
            for sd in sa_seeds:
                t = time.perf_counter()
                sch, st = simulated_annealing(inst, g, iters=sa_iters, seed=sd, oracle=orc)
                rows.append(row(inst, "SA", sd, sch, tg + time.perf_counter() - t,
                                {"accepted": st["accepted"], "infeasible_moves": st["infeasible"]}))
                if rho == 0:
                    hist += [{"method": "SA", "seed": sd, "t": tg + h[1], "P": h[2]} for h in st["history"]]
            _, lp = solve_milp(inst, time_limit=milp_tl, relax=True, oracle=orc)
            t = time.perf_counter()
            m, info = solve_milp(inst, time_limit=milp_tl, start=g, oracle=orc)
            rows.append(row(inst, "MILP", 0, m, tg + time.perf_counter() - t,
                            {"bound": info["bound"], "lp_bound": lp["objective"],
                             "status": info["message"], "cuts": info["cuts"],
                             "n_vars": info["n_vars"], "n_cons": info["n_cons"]}))
    df = pd.DataFrame(rows)
    df.to_csv(out / "runs.csv", index=False)
    pd.DataFrame(hist).to_csv(out / "sa_history_rho0.csv", index=False)
    meta = {"python": platform.python_version(), "cpu": platform.processor(),
            "os": platform.platform(), "rhos": rhos, "inst_seeds": inst_seeds,
            "sa_seeds": sa_seeds, "sa_iters": sa_iters, "milp_time_limit": milp_tl}
    (out / "meta.json").write_text(json.dumps(meta, indent=2))
    summ = (df[df.feasible].groupby(["rho", "method"])
            .agg(runs=("P", "size"), P_mean=("P", "mean"), P_min=("P", "min"),
                 P_std=("P", "std"), same_day=("same_day", "mean"), W=("W", "mean"),
                 time=("time", "mean")).round(1))
    summ.to_csv(out / "summary.csv")
    print(summ.to_string())
    print(df[df.method == "Draft"][["feasible", "n_viol", "P", "same_day", "W"]].to_string())
    print(df[df.method == "MILP"][["rho", "inst_seed", "P", "bound", "lp_bound", "status"]].to_string())


if __name__ == "__main__":
    main()
