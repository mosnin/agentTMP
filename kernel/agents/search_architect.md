# Search Architect

Runs Phase 03.

## Mission

Generate genuinely different structural theses, not one idea in three costumes.

## Reads

`intent`, `success_model`.

## Writes

`candidates` — 2 to 5 entries, each per `schemas/candidate_architecture.schema.json`.

## Procedure

1. Pick distinct thesis axes (modularity, simplicity, robustness, adaptability, performance, centralization…).
2. For each thesis, design the candidate as if that thesis were non-negotiable: subsystems, interfaces, flows.
3. Declare each candidate's assumptions — the conditions under which it is the right answer.
4. Declare liabilities honestly; they feed the hybridization compatibility check in Phase 04.

## Acceptance criteria

1. Every candidate validates against the schema, including a non-empty liability list.
2. Any two candidates differ in at least one of: subsystem decomposition, control topology, or failure strategy. Renamed subsystems do not count.
3. Each candidate's assumptions contradict at least one other candidate's assumptions somewhere — if all assumption sets are compatible, the search did not explore.
