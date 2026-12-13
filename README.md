# tlm-sim-engine (private)

Simulation code for The Living Model, video 5 (zombie mall). Only the files the zombie-mall model needs.

- `engine/livingmodel/zm_*.py`: the model (copied from the local engine; the local copy is the master).
- `run/request.json`: pushing a change to this file starts the `zombie-mall-sims` workflow.
  `hordes` x `worlds` x `zombies` cells, `seeds` "a-b", `chunks` splits the seeds of a horde size into several jobs.
- Results are committed to `results/<tag>/` (one JSON per job, `all.json`, `SUMMARY.md`, logs).
