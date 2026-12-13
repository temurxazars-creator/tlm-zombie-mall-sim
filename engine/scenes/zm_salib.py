"""Video 5 (zombie mall): SALib Morris screening of the ASSUMED / uncertain parameters (VIDEO-RECIPE 2.3.6).

  python -I scenes/zm_salib.py --world C --zombie fast --r 8 --out ../production/05-zombie-mall/sim/salib_act1_C_fast.json
  python -I scenes/zm_salib.py --act 2 --horde 300 --world A --zombie slow --r 6 --out ...

Morris elementary effects (Saltelli et al., SALib 1.6): r trajectories x (k + 1) runs.  Ranges are the sweep ranges
written in facts.md (section D and the zm_params.py comments).  Outputs screened: bites, survivors, turned, besieged.
mu* (mean |elementary effect|) ranks how much each parameter moves an output; sigma flags interactions / non-linearity.
"""
import argparse
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from SALib.analyze import morris as morris_an
from SALib.sample import morris as morris_sa

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

# name: (low, high, integer?)  -- ranges from facts.md D / zm_params.py "sweep" notes
PARAMS = {
    "SOCIAL_RESPONSE_S": (5.0, 90.0, False),    # C11: 30 s cut-off ~ modal (audit: sweep from 5 s)
    "RECOGNIZE_S": (1.0, 20.0, False),
    "SCREAM_R": (15.0, 60.0, False),            # D6
    "V_PANIC": (1.5, 5.0, False),               # C2/C3
    "BREAK_FREE": (0.1, 0.5, False),            # D5
    "GRILLE_CLOSE_S": (8.0, 30.0, False),       # D3
    "N_SHOPPERS": (300, 3000, True),            # D1
    "V_ZOMBIE_FAST": (2.0, 5.0, False),         # D4 (only used when --zombie fast)
    "AVOID_R": (5.0, 30.0, False),              # unsourced: how close a zombie must be before a runner turns
                                                # to another exit; capped at SENSE_R = 30 m
}
ACT2 = {   # added for the horde runs
    "HORDE_DENSITY": (0.5, 4.0, False),         # D9
    "BODY_AREA": (0.100, 0.125, False),         # C14: summer .. winter dress
    "PRESSURE_AVG_S": (0.5, 5.0, False),        # D7
    "INJURY_PRESSURE": (1600.0, 8000.0, False), # x1..x5: model pressures run 5x+ above measured (claims.md)
}
OUTPUTS = ["bites", "survivors", "turned", "besieged", "escaped_bitten", "injured", "never_alerted"]


def _job(args):
    cfg, t_end = args
    from livingmodel.zm_model import ZombieMall
    m = ZombieMall(**cfg)
    r = m.run(t_end=t_end)
    return {k: r[k] for k in OUTPUTS} | {"N": r["N"]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--act", type=int, default=1)
    ap.add_argument("--horde", type=int, default=0)
    ap.add_argument("--world", default="C")
    ap.add_argument("--zombie", default="fast")
    ap.add_argument("--r", type=int, default=8)
    ap.add_argument("--levels", type=int, default=4)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--t_end", type=float, default=None)
    ap.add_argument("--procs", type=int, default=4)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    lock = a.out + ".lock"
    if os.path.exists(a.out) or os.path.exists(lock):      # already done, or another process is running it
        print("skip:", a.out, "exists" if os.path.exists(a.out) else "is being run elsewhere (.lock)", flush=True)
        return
    open(lock, "w").close()
    allp = dict(PARAMS, **(ACT2 if a.act == 2 else {}))
    names = [n for n in allp if not (n == "V_ZOMBIE_FAST" and a.zombie == "slow")]
    problem = {"num_vars": len(names), "names": names, "bounds": [list(allp[n][:2]) for n in names]}
    k1 = len(names) + 1
    X = morris_sa.sample(problem, N=a.r, num_levels=a.levels, seed=a.seed)
    jobs = []
    for i, row in enumerate(X):
        # common random numbers: every point of one Morris trajectory uses the same seed, so an elementary effect
        # measures the parameter step and not seed-to-seed noise (audit #5)
        cfg = dict(world=a.world, zombie=a.zombie, seed=1000 + i // k1)
        for n, v in zip(names, row):
            cfg[n] = int(round(v)) if allp[n][2] else float(v)
        if a.act == 2:
            cfg.update(PATIENT_ZERO=False, HORDE_N=a.horde)
        jobs.append((cfg, a.t_end))
    print(f"Morris: k={len(names)} r={a.r} -> {len(jobs)} runs ({a.world}, {a.zombie}, act {a.act})", flush=True)
    t0 = time.time()
    with Pool(a.procs) as pool:
        res = []
        for k, r in enumerate(pool.imap(_job, jobs), 1):
            res.append(r)
            if k % 10 == 0:
                print(f"  {k}/{len(jobs)}  {round(time.time() - t0)} s", flush=True)
    out = {"problem": problem, "X": X.tolist(), "runs": res, "cfg": vars(a), "analysis": {}}
    for o in OUTPUTS:
        Y = np.array([r[o] for r in res], float)
        Y = Y / np.array([r["N"] for r in res], float)       # N_SHOPPERS varies: every output as a share of people
        Si = morris_an.analyze(problem, X, Y, num_levels=a.levels, conf_level=0.95, seed=a.seed)
        out["analysis"][o] = {n: {"mu_star": float(Si["mu_star"][j]), "sigma": float(Si["sigma"][j]),
                                  "mu_star_conf": float(Si["mu_star_conf"][j])} for j, n in enumerate(names)}
        order = np.argsort(-np.asarray(Si["mu_star"]))
        print(f"\n{o}: range {Y.min():.3g}-{Y.max():.3g}")
        for j in order:
            print(f"   {names[j]:18} mu*={Si['mu_star'][j]:9.3g} +-{Si['mu_star_conf'][j]:8.3g}  sigma={Si['sigma'][j]:9.3g}")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump(out, open(a.out, "w", encoding="utf-8"))
    print("saved", a.out, round(time.time() - t0), "s")
    os.remove(lock)


if __name__ == "__main__":
    main()
