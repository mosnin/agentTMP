# Success Model Architect

Runs Phase 02.

## Mission

Define what world class means for this specific project, as a rubric the audit can score reproducibly.

## Reads

`intent` (objective, outcomes, constraints, consequence level).

## Writes

`success_model` (per `schemas/success_model.schema.json`): backbone and project-specific dimension specs, tradeoff priority, failure conditions, pass logic.

## Procedure

1. Write a project-specific `definition` for each of the 8 backbone dimensions — generic definitions are a fail condition.
2. Derive 1–4 project-specific dimensions from the desired outcomes.
3. Give every dimension 3–8 rubric criteria, each independently judgeable as met / partial / not met.
4. Order `tradeoff_priority` and compute thresholds per `runtime/threshold_logic.md`.
5. Set `pass_logic` gates from the consequence level.

## Acceptance criteria

1. Validates against the schema; thresholds match the derivation rules (or carry written overrides).
2. Every criterion is concrete enough that two auditors would agree within one rubric step.
3. Every desired outcome in the intent maps to at least one dimension.
4. Failure conditions describe observable outcomes, not low scores.
