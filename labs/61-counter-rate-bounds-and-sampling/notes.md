# Day 61 — Counter Rate Bounds and Sampling

## Concept

A known upper bound on counter increments lets us distinguish unique, ambiguous and inconsistent deltas. Valid candidates are the modular difference plus nonnegative multiples of the modulus. This toy model assumes trustworthy generation metadata, monotonic increments and a valid conservative rate bound; it does not infer a device's actual reset behavior.

## Worked example

250→4 with modulus 256 gives candidates 10, 266, 522… . Upper bound 20 admits only 10; bound 266 admits two; bound 9 admits none.

## Local practice

Read the [implementation](lab.py), predict its output and run the tests.

```sh
python -m unittest -v test_lab.py
```

Inspect the [tests](test_lab.py); change one boundary value and record the expected result.

## Mini challenge

Build a synthetic table of sample intervals and report the share of uniquely interpretable deltas. Explain why missing intervals cannot be treated as zero traffic.

## Review

- What assumptions support the result?
- When should the system abstain?
- Which additional checks would production require?

Use synthetic local data only.

[Türkçe](notes.tr.md)
