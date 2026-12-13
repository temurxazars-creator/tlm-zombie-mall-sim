"""Merge the per-job result files of one request into all.json and write SUMMARY.md."""
import json
import subprocess
import sys
from pathlib import Path

d = Path(sys.argv[1])
expected = json.loads(sys.argv[2]) if len(sys.argv) > 2 else []
runs, lines = [], []
for f in sorted(d.glob("h*_s*.json")):
    part = json.loads(f.read_text())
    runs += part
    w = [r["wall_s"] for r in part]
    lines.append(f"| {f.stem} | {len(part)} | {round(sum(w))} | {max(w) if w else 0} |")
runs.sort(key=lambda r: (r["cfg"].get("HORDE_N", 0), r["world"], r["zombie"], r["seed"]))
(d / "all.json").write_text(json.dumps(runs))
have = {f.stem for f in d.glob("h*_s*.json")}
missing = [j["name"] for j in expected if j["name"] not in have]
out = [f"# {d.name}", "", f"runs: {len(runs)}; job files: {len(have)}; missing jobs: {len(missing)}", ""]
if missing:
    out += ["Missing (failed or cancelled):", *[f"- {m}" for m in missing], ""]
lay = d / "layout_hashes.txt"
if lay.exists():
    out += ["Layout check: " + lay.read_text().strip().splitlines()[-1], ""]
out += ["| job | runs | sum wall s | max wall s |", "|---|---|---|---|", *lines, ""]
if runs:
    s = subprocess.run([sys.executable, "-I", "engine/scenes/zm_summary.py", str(d / "all.json")],
                       capture_output=True, text=True)
    out += ["```", s.stdout.strip(), s.stderr.strip(), "```"]
(d / "SUMMARY.md").write_text("\n".join(out) + "\n")
print("\n".join(out[:8]))
