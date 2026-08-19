# Reroute Logic

Map weak dimensions back to the shallowest stage capable of fixing them. When and how a reroute triggers — including multi-failure escalation, repeat-failure escalation, overdrive, and loop limits — is defined in `runtime/threshold_logic.md`; this file defines the mapping.

## Dimension-to-phase mapping

| Weakness | Reroute target |
|---|---|
| unresolved ambiguity, objective drift | `intent_compiler` |
| generic or unjudgeable rubric criteria, wrong thresholds | `success_model_generator` |
| poor candidate diversity, missing structural theses | `architecture_search` |
| weak ranking logic, unjustified selection, missed or bad grafts | `comparative_reasoning` |
| weak interfaces, missing feedback loops, adaptation or containment gaps | `structural_synthesis` |
| weak evidence behind otherwise sound structure | `audit_and_routing` (substantiation pass) |
| blueprint/package divergence, missing artifacts | `packaging` |

## Rules

1. The failing dimension's `weakness_note` must name the phase that introduced the defect; the reroute target is that phase, not merely the phase where the symptom surfaced.
2. When multiple failing dimensions map to different phases, reroute to the shallowest — deeper work is usually invalidated by shallower fixes.
3. A reroute preserves everything the audit did not flag (see `kernel/agents/mutation_architect.md`).
