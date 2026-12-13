"""Rebuild data/mall/outline_m.npy from its JSON copy (git keeps text; the float values round-trip exactly)."""
import json
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parents[1] / "data" / "mall"
np.save(root / "outline_m.npy", np.array(json.loads((root / "outline_m.json").read_text()), dtype=np.float64))
print("wrote", root / "outline_m.npy")
