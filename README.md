# tlm-sim-engine (private)

Simulation code for The Living Model, video 5 (zombie mall). Only the files the zombie-mall model needs.

- `engine/livingmodel/zm_*.py`: the model (copied from the local engine; the local copy is the master).
- `run/request.json`: pushing a change to this file starts the `zombie-mall-sims` workflow.
  `hordes` x `worlds` x `zombies` cells, `seeds` "a-b", `chunks` splits the seeds of a horde size into several jobs.
- Results are committed to `results/<tag>/` (one JSON per job, `all.json`, `SUMMARY.md`, logs).

## Data and credits

- `data/mall/outline_m.json`: building outline of Monroeville Mall derived from OpenStreetMap
  (way 209286045). © OpenStreetMap contributors, available under the Open Database License (ODbL),
  https://www.openstreetmap.org/copyright.
- Crowd model: social force model of Helbing, Farkas & Vicsek (2000), "Simulating dynamical features of escape panic", Nature 407.
- Results are model output, not predictions of real events.
