"""Summarise zm_batch.py results: per (horde, world, zombie) the median and range over seeds, and the named people.

  python -I scenes/zm_summary.py ../production/05-zombie-mall/sim/act1_s0-4.json
"""
import json
import sys
from collections import defaultdict

import numpy as np

KEYS = ["survivors", "survived_aware", "never_alerted", "escaped_clean", "hidden_clean", "escaped_bitten", "bites",
        "turned", "zombies_now", "zombies_out", "zombies_killed", "injured", "besieged", "stores_closed",
        "stores_breached", "max_density", "horde_in", "t_end"]


def main(path):
    runs = json.load(open(path, encoding="utf-8"))
    g = defaultdict(list)
    for r in runs:
        c = r["cfg"]
        g[(c.get("HORDE_N", 0), c["world"], c["zombie"])].append(r)
    print(f"{path}: {len(runs)} runs")
    print("cell = median [min-max] over seeds; N people =", runs[0]["N"])
    hdr = f"{'horde':>5} {'world':5} {'zombie':6} {'n':>2} " + " ".join(f"{k[:12]:>16}" for k in KEYS)
    print(hdr)
    for key in sorted(g):
        rs = g[key]
        cells = []
        for k in KEYS:
            v = np.array([r[k] for r in rs], float)
            cells.append(f"{np.median(v):>6.0f} [{v.min():.0f}-{v.max():.0f}]" if k != "max_density"
                         else f"{np.median(v):>6.2f} [{v.min():.1f}-{v.max():.1f}]")
        print(f"{key[0]:>5} {key[1]:5} {key[2]:6} {len(rs):>2} " + " ".join(f"{c:>16}" for c in cells))
    print("\nnamed people: how many runs (of n) each ended in each state; b = ever bitten")
    for key in sorted(g):
        rs = g[key]
        line = []
        for name in rs[0]["named"]:
            states = defaultdict(int)
            for r in rs:
                s = r["named"][name]["state"] + ("+b" if r["named"][name]["bitten"] else "")
                states[s] += 1
            line.append(name + ": " + ", ".join(f"{s} {n}" for s, n in sorted(states.items(), key=lambda t: -t[1])))
        print(f"{key}:\n   " + "\n   ".join(line))


if __name__ == "__main__":
    main(sys.argv[1])
