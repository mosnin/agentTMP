# Confidence Vector Model

This file defines how audit numbers are produced. The goal is that two independent auditors, given the same package and the same success model, land within one rubric step of each other on every dimension.

## Inputs

1. the success model, which defines each dimension's `definition`, `criteria` (rubric checklist), and `threshold`
2. the current package state
3. the previous audit vector, if one exists

## Procedure per dimension

### 1. Judge each criterion

For every criterion in the dimension's rubric, record:

- **value**: `1.0` met, `0.5` partially met, `0.0` not met
- **evidence_tier**: the strongest form of support the package offers for that judgment
  - `0.25` — assertion only: the package claims it, nothing backs it
  - `0.50` — cross-reference: another package section independently corroborates it (e.g. a claimed feedback loop actually appears in `synthesis.feedback_loops` with named endpoints)
  - `0.75` — worked walkthrough: a concrete scenario in the package traces through the mechanism end to end
  - `1.00` — external test: a measurement, simulation, or downstream build result outside the package confirms it

A criterion may not score `1.0` value with `0.25` evidence. If the only support is an assertion, cap the value at `0.5`.

### 2. Compute the dimension result

- `score` = mean of criterion values, rounded to 2 decimals
- `evidence` = mean of criterion evidence tiers, rounded to 2 decimals
- `uncertainty` = `(1 - evidence) * (0.5 + 0.5 * p)`, rounded to 2 decimals, where `p` is the fraction of criteria judged partial (`0.5`)
- `delta` = `score` minus this dimension's score in the previous audit vector; `null` on the first pass

### 3. Assign status

Using the dimension's `threshold` and the model's `pass_logic` (`evidence_floor`, `uncertainty_ceiling`, `watch_margin`, default `0.05`):

- **fail** if `score < threshold` OR `evidence < evidence_floor` OR `uncertainty > uncertainty_ceiling`
- **watch** if it passes all three gates but `score < threshold + watch_margin`
- **pass** otherwise

A failing dimension must also carry a `weakness_note` (what is weak and which phase introduced it) and a `reroute_target` (per `audits/reroute_logic.md`). A score without a diagnosis is not an audit.

## Recording

The full `criteria_results` array should be recorded for at least every failing or watch dimension, and for the top two `tradeoff_priority` dimensions on every pass, so the ledger shows how the numbers were derived, not just what they were.

## Rules

1. Confidence is never used alone; a high score with assertion-tier evidence is a fail on the evidence gate, not a pass.
2. Evidence tiers are about the package, not the auditor's intuition. "I believe it would work" is tier 0.25.
3. Rubric criteria are fixed for the life of an iteration. If a criterion turns out to be wrong, that is a success-model defect: reroute to `success_model_generator`, do not silently rescore.
