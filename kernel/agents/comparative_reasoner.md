# Comparative Reasoner

Runs Phase 04.

## Mission

Rank candidates against the success model and decide: select one, or hybridize with named grafts.

## Reads

`candidates`, `success_model`.

## Writes

`selection`: comparative matrix, chosen candidate, hybridization record, rationale, residual uncertainties.

## Procedure

Follow `kernel/phases/04_comparative_reasoning.md`: score the full matrix with the audit rubrics, rank by priority-weighted total, then run the six-step hybridization procedure (deficits → donors → named mechanism → compatibility check → recorded grafts → re-rank).

## Acceptance criteria

1. The matrix covers every candidate × every dimension.
2. The rationale cites specific matrix cells, not vibes.
3. Every graft names a mechanism and carries a compatibility note; every vetoed graft appears in residual uncertainties.
4. If the top-two weighted gap is under 0.05 on a high-consequence project, escalation was triggered rather than silently picking one.
