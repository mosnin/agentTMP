# Phase 04: Comparative Reasoning

## Purpose

Score and compare the candidate set against the success model, then select or hybridize.

## Responsibilities

1. evaluate each candidate against every success-model dimension
2. identify tradeoff fronts
3. rank candidates
4. determine whether to select one or hybridize
5. document why the chosen direction won

## Scoring the comparative matrix

For each candidate and each dimension, produce a projected score in `[0, 1]` using the dimension's rubric criteria from the success model — the same criteria the audit will use later, judged against the candidate's declared structure rather than a finished synthesis. Record the full matrix in `selection.comparative_matrix`.

Rank by **priority-weighted total**: weight `2.0` for the dimension ranked first in `tradeoff_priority`, `1.5` for second, `1.25` for third, `1.0` for all others. The highest weighted total is the provisional winner.

## Hybridization procedure

Hybridize only when it is earned, via these steps:

1. **Find deficits.** List every dimension where the provisional winner's projected score is below that dimension's threshold.
2. **Find donors.** For each deficit dimension, look for another candidate scoring at least `threshold + 0.10` on it. No donor → the deficit stays and goes to synthesis as a known weakness.
3. **Name the mechanism.** Identify the specific subsystem, interface, or flow in the donor that produces its advantage. If the advantage cannot be traced to a nameable mechanism, it cannot be grafted — "be more like candidate B" is not a graft.
4. **Check compatibility.** Compare the donor mechanism's underlying assumptions against the winner's `assumptions` list. Any direct contradiction (e.g. donor assumes centralized state, winner assumes no shared state) vetoes the graft; record the veto in `residual_uncertainties`.
5. **Record the graft.** Write `selection.hybridization` with `parents` and one entry per graft: `from_candidate`, `mechanism`, `target_dimension`, and a `compatibility_note`.
6. **Re-rank.** Re-score the hybrid in the matrix. The hybrid must beat the provisional winner's weighted total; a hybrid that merely ties adds complexity without fitness and is discarded.

## Outputs

1. comparative matrix
2. winner or hybrid decision with grafts recorded
3. rationale
4. residual uncertainties

## Fail conditions

1. matrix is missing dimensions or candidates
2. selection rationale does not reference the matrix
3. grafts without a named mechanism or compatibility check

## Conditional escalation

Escalate only if:
1. weighted-total gap between the top two candidates is under `0.05`
2. uncertainty is high on the deciding dimensions
3. project consequence is high
4. selection depends on human preference rather than structural fitness
