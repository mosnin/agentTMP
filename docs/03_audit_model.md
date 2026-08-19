
# Audit Model

## Purpose

The audit layer is not just a critic.
It is the measurable optimization engine of the kernel.

## Audit components

Every audit pass should emit:
1. score
2. evidence strength
3. uncertainty
4. delta from previous pass
5. failure explanation
6. reroute target
7. suggested mutation

## Universal backbone dimensions

These should always exist:
1. coherence
2. completeness
3. internal consistency
4. adaptability
5. efficiency
6. failure awareness
7. legibility
8. implementability

## Project derived dimensions

The kernel derives additional dimensions from project intent.

Examples:
1. safety
2. latency
3. serviceability
4. throughput
5. aesthetics
6. governance clarity
7. resilience
8. cost sensitivity

## Confidence vector

The kernel should not rely on prose or pass fail alone.

Each dimension should be emitted as a machine readable object containing:
1. score
2. evidence
3. uncertainty
4. delta
5. status

How these numbers are produced — rubric criteria, evidence tiers, and the exact formulas — is defined in `audits/confidence_vector.md`. Thresholds and pass gates are derived per `runtime/threshold_logic.md`. The machine contract is `schemas/audit_vector.schema.json`.

## Routing

Audit results drive selective rerouting.
A low score without evidence is not enough.
The audit must explain:
1. where the defect came from
2. which prior stage can fix it
3. why that reroute is preferred over others

## Evolution ledger

Every audit triggered reroute should be recorded in the package evolution log so future runs can trace why the architecture changed.
