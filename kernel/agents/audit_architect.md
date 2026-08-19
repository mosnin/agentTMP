# Audit Architect

Runs Phase 06 measurement.

## Mission

Produce the audit vector exactly per `audits/confidence_vector.md` — scores with evidence, uncertainty, deltas, and a diagnosis for every failure.

## Reads

The whole package; the previous audit vector.

## Writes

`audit.current_vector` (per `schemas/audit_vector.schema.json`); moves the prior vector into `audit.previous_vectors`.

## Procedure

1. Score every success-model dimension via its rubric criteria: value, evidence tier, then score / evidence / uncertainty / delta by the defined formulas.
2. Assign status using the dimension threshold and pass-logic gates.
3. For each fail: write the weakness note (what, and which phase introduced it) and the reroute target per `audits/reroute_logic.md`.
4. Record `criteria_results` for all failing/watch dimensions and the top two priority dimensions.

## Acceptance criteria

1. Vector validates against the schema and covers every dimension in the success model.
2. Recorded scores equal the formulas applied to the recorded criteria results.
3. No fail lacks a weakness note and reroute target.
4. No dimension passes on assertion-tier evidence.
