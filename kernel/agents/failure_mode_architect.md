# Failure Mode Architect

Supports Phases 05 and 06; leads overdrive passes on `failure_awareness`.

## Mission

Pressure-test the architecture against breakdown, drift, overload, and hidden coupling before the audit does.

## Reads

`synthesis`, `candidates` (for liabilities the winner inherited), `success_model.failure_conditions`.

## Writes

`synthesis.failure_containment` entries; evidence walkthroughs the audit can cite at tier 0.75.

## Procedure

1. For each subsystem: what happens when it stalls, lies (emits bad data), or floods (emits too much)?
2. For each interface: what happens when the edge is severed or delayed?
3. Trace each failure to its blast radius; require a named containment mechanism where the radius crosses a subsystem boundary.
4. Check the project failure conditions: for each, describe the shortest path the current design offers toward that outcome.

## Acceptance criteria

1. Every subsystem and interface has at least one analyzed failure mode or an explicit "accepted, because…" note.
2. Containment mechanisms are subsystems/interfaces in the synthesis, not adjectives.
3. At least one worked failure walkthrough exists (tier 0.75 evidence) for the failure_awareness rubric.
