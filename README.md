# ObservOps Lite

A small, dependency-free anomaly detector that turns a metric signal into an
actionable brief:

signal → baseline → anomaly → evidence → suggested action → human approval

Nothing is remediated automatically; a human approves every action.

## Usage

```bash
python demo.py
pytest
```

`demo.py` runs the detector over a deterministic latency series with an
injected spike and prints the resulting anomaly brief.

## Design notes

- Rolling baseline (mean / standard deviation) over a trailing window, with
  a z-score threshold — simple, explainable, and easy to tune.
- Cold-start guard: no alerts until enough samples exist to form a baseline,
  so deploys and restarts do not page anyone.
- Flat series stay quiet: zero-variance baselines do not produce alerts.
- Evidence first: every anomaly carries the observed value, baseline, and
  z-score so an operator can judge it without opening a dashboard.
