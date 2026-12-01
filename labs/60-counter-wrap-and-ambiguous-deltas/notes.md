# Day 60 — Counter Wrap and Ambiguous Deltas

## Concept

A lower counter value can mean wrap or reset. Modular subtraction is valid only when the generation is unchanged and increments are known to be fewer than the modulus. Unknown continuity yields no delta.

## Worked example

8-bit counter 250→4, same generation and fewer than 256 increments: (4−250) mod 256 = 10. Without the bound: unknown.

## Local practice

1. Read [the implementation](lab.py); predict the example's outcome.
2. In this directory run:

```sh
python -m unittest -v test_lab.py
```

3. Review [the regression tests](test_lab.py) and identify each boundary condition.
4. Change one synthetic input and record expected versus observed results.

## Mini challenge

Derive a conservative increment bound from a maximum rate and sampling interval.

## Review

- Which assumptions are needed for the result?
- Which boundary case changes the decision?
- What does this model not establish about a real system?

Use synthetic local data only; no external service is required.

[🇹🇷 Türkçe](notes.tr.md)
