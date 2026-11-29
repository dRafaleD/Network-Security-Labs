# Day 58 — Flow Window Gaps and Observation Limits

## Learning objectives

Monitoring intervals describe observation opportunities, not proof of traffic absence. Merge half-open intervals and report missing time explicitly; never count overlapping seconds twice.

## Worked example

Coverage [0,5), [3,8), [10,12) in a 12-second window leaves [8,10) unobserved.

## Local exercise

Run the companion `flow_gaps.py` on the supplied synthetic cases. Predict each result first, then compare with the assertions. No network, credentials or real artifacts are needed.

## Review questions

1. What invariant must hold before returning a positive conclusion?
2. What happens at the boundary in the example?
3. Which conclusions remain unsupported by this model?

## Mini challenge

Add one empty-input case, one exact-boundary case and one conflicting-input case where applicable. Document the expected outcome before running it.

## Limits

This is a teaching model, not a production security control. Keep unknown results distinct from verified negatives.
