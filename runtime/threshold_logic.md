# Threshold Logic

Thresholds are partly universal and partly project derived. This file makes the derivation deterministic: given an intent and a tradeoff priority, two people should compute the same thresholds.

## Deriving dimension thresholds (Phase 02)

Start from the universal base and apply modifiers in order:

1. **Base**: every dimension starts at `0.70`.
2. **Priority bump**: the dimension ranked first in `tradeoff_priority` gets `+0.10`; the dimensions ranked second and third get `+0.05`.
3. **Consequence shift**: if `intent.consequence_level` is `high`, add `+0.05` to every dimension; if `low`, subtract `0.05`.
4. **Clamp** to `[0.60, 0.90]`.

The result is written into each dimension's `threshold` in the success model. Phase 02 may override a computed threshold only with a written justification in the dimension's `definition`.

## Evidence and uncertainty gates

| consequence_level | evidence_floor | uncertainty_ceiling |
|---|---|---|
| low | 0.40 | 0.45 |
| medium | 0.50 | 0.35 |
| high | 0.60 | 0.25 |

These go into `pass_logic` and apply to every dimension unless a dimension spec overrides them (overrides may only be stricter).

## Reroute trigger algorithm (Phase 06)

After computing the audit vector:

1. **No fails** → advance to the next phase. Dimensions in `watch` do not block, but they are re-checked next pass and their criteria must be recorded.
2. **1–2 failing dimensions** → reroute to the shallowest phase that can fix them, per the mapping in `audits/reroute_logic.md`. If the failing dimensions map to different phases, reroute to the shallowest (earliest) of them; deeper fixes are usually invalidated by shallower ones.
3. **3 or more failing dimensions** → the defect is unlikely to be local. Reroute one phase shallower than the mapping suggests (e.g. mapping says `structural_synthesis` → go to `comparative_reasoning`).
4. **Repeat failure**: if a dimension fails again after a reroute targeted it, escalate the next reroute one phase shallower than last time. A mutation that didn't move the score was aimed at the wrong layer.
5. **Overdrive**: if any dimension scores below `threshold - 0.15`, enter overdrive mode for that dimension — a focused specialist pass on that dimension alone, before the general reroute.

## Limits

- Maximum **3 reroutes targeting the same phase** per project.
- Maximum **6 reroutes total** per project.

Hitting either limit means the kernel is looping, not converging: stop, set `routing_state.status: escalated`, and surface to a human with the evolution ledger as the case file. Track the count in `routing_state.reroute_count`.

## Worked example

Project with `tradeoff_priority: [adaptability, resilience, efficiency]` and `consequence_level: medium`:

- adaptability: `0.70 + 0.10 = 0.80`
- resilience: `0.70 + 0.05 = 0.75`
- efficiency: `0.70 + 0.05 = 0.75`
- all other dimensions: `0.70`
- gates: evidence_floor `0.50`, uncertainty_ceiling `0.35`

An audit pass then finds adaptability at `0.64`: that is a fail (and below `0.80 - 0.15 = 0.65`, so overdrive triggers). Weak adaptation paths map to `structural_synthesis`, so the reroute target is `structural_synthesis` with a focused adaptability pass first.
