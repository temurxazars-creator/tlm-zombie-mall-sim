"""Video 5 (zombie mall): batch runs for Act 1 (one zombie inside) and Act 2 (a horde at the doors).

  python -I scenes/zm_batch.py --act 1 --seeds 0-29 --out ../production/05-zombie-mall/sim/act1.json
  python -I scenes/zm_batch.py --act 2 --horde 10,30,100,300,1000 --seeds 0-4 --out ...

Each job is one ZombieMall run (worlds A/B/C x slow/fast zombie x seed [x horde size]).  Results are written as a
JSON list (one dict per run, the time series dropped unless --series).  4 worker processes by default.
"""
import argparse
import ast
import json
import os
import sys
import time
from multiprocessing import Pool

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def _job(cfg):
    from livingmodel.zm_model import ZombieMall
    t0 = time.time()
    kw = dict(cfg)
    keep_series = kw.pop("_series", False)
    t_end = kw.pop("_t_end", None)
    m = ZombieMall(**kw)
    r = m.run(t_end=t_end)
    if not keep_series:
        r.pop("series", None)
    r["cfg"] = {k: v for k, v in cfg.items() if not k.startswith("_")}
    r["wall_s"] = round(time.time() - t0, 1)
    return r


def _seeds(s):
    if "-" in s:
        a, b = s.split("-")
        return list(range(int(a), int(b) + 1))
    return [int(v) for v in s.split(",")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--act", type=int, default=1)
    ap.add_argument("--worlds", default="A,B,C")
    ap.add_argument("--zombies", default="slow,fast")
    ap.add_argument("--seeds", default="0-4")
    ap.add_argument("--horde", default="100")
    ap.add_argument("--t_end", type=float, default=None)
    ap.add_argument("--set", default="", help="extra params, e.g. N_SHOPPERS=3000,V_PANIC=2.0")
    ap.add_argument("--procs", type=int, default=4)
    ap.add_argument("--series", action="store_true")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    extra = {}
    for kv in filter(None, a.set.split(",")):
        k, v = kv.split("=")
        try:
            extra[k] = ast.literal_eval(v)      # 1e5, -2, False, (0, 1) ...
        except (ValueError, SyntaxError):
            extra[k] = v
    jobs = []
    hordes = [int(h) for h in a.horde.split(",")] if a.act == 2 else [0]
    for h in hordes:
        for w in a.worlds.split(","):
            for z in a.zombies.split(","):
                for s in _seeds(a.seeds):
                    cfg = dict(world=w, zombie=z, seed=s, _t_end=a.t_end, _series=a.series, **extra)
                    if a.act == 2:
                        cfg.update(PATIENT_ZERO=False, HORDE_N=h)
                    jobs.append(cfg)
    # longest jobs first (bigger hordes, fast zombies) so the pool ends together
    jobs.sort(key=lambda c: (-c.get("HORDE_N", 0), c["zombie"] != "fast"))
    t0 = time.time()
    out = []
    with Pool(a.procs) as pool:
        for k, r in enumerate(pool.imap_unordered(_job, jobs), 1):
            out.append(r)
            c = r["cfg"]
            print(f"[{k}/{len(jobs)}] {c.get('HORDE_N', 0):>4} {c['world']} {c['zombie']:4} s{c['seed']:<2} "
                  f"surv={r['survivors']:4} esc={r['escaped_clean']:4} hid={r['hidden_clean']:4} "
                  f"bites={r['bites']:4} inj={r['injured']:3} bes={r['besieged']:4} rho={r['max_density']:.1f} "
                  f"t={r['t_end']:.0f}s wall={r['wall_s']}s", flush=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f)
    print("saved", a.out, "jobs", len(out), "total", round(time.time() - t0), "s")


if __name__ == "__main__":
    main()
