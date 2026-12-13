"""Hash every array of the mall layout cache and compare with the hashes from the local Windows build."""
import hashlib
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parents[1]
z = np.load(root / "data" / "mall" / "layout_v1.npz")
local = dict(l.split() for l in (root / "tools" / "layout_hashes_local.txt").read_text().splitlines() if l.strip())
bad = 0
for k in z.files:
    h = hashlib.sha256(np.ascontiguousarray(z[k]).tobytes()).hexdigest()
    ok = local.get(k) == h
    bad += not ok
    print(f"{k:14} {h[:16]} {'MATCH' if ok else 'MISMATCH'}")
print("LAYOUT", "IDENTICAL TO LOCAL" if bad == 0 else f"DIFFERS IN {bad} ARRAYS")
