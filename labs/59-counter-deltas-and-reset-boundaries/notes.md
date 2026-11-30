# Day 59 — Counter Deltas and Reset Boundaries

## Concept

Cumulative counters can reset. Negative deltas or generation changes invalidate the interval; long gaps are unknown, not zero traffic. No wraparound assumption without counter-width evidence.

## Worked example

t=0 counter=100, t=5 counter=150, same generation: delta 50. Generation B with counter 3 is discontinuous.

## Run locally

```sh
python counter_review.py
python -m unittest -v test_lab.py
```

Inspect [implementation](counter_review.py) and [regression tests](test_lab.py). Predict the negative and boundary outcomes before running.

## Mini challenge

Compare a zero delta at the maximum permitted sampling gap with a positive delta beyond it.

## Evidence limits

Use only the supplied synthetic data. Document assumptions and unknown outcomes; this is not a production control.
