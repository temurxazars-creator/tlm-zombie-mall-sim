"""Turn run/request.json into the job matrix (printed as GitHub step outputs)."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
q = json.loads((root / "run" / "request.json").read_text())
a, b = (int(v) for v in q["seeds"].split("-"))
seeds = list(range(a, b + 1))
chunks = {int(k): int(v) for k, v in q.get("chunks", {}).items()}
jobs = []
for h in q["hordes"]:
    n = max(1, chunks.get(h, 1))
    size = -(-len(seeds) // n)
    for c in range(n):
        part = seeds[c * size:(c + 1) * size]
        if not part:
            continue
        for w in q["worlds"]:
            for z in q["zombies"]:
                s = f"{part[0]}-{part[-1]}"
                jobs.append({"horde": h, "world": w, "zombie": z, "seeds": s, "name": f"h{h}_{w}_{z}_s{s}"})
print("matrix=" + json.dumps(jobs))
print("tag=" + q["tag"])
print("act=" + str(q.get("act", 2)))
print("set=" + q.get("set", ""))
