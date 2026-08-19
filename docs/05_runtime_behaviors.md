
# Runtime Behaviors

## Modes

The runtime may operate in different modes.

### Standard
Balanced exploration and correction.

### Search Heavy
More candidate architectures, deeper comparison, slower convergence.

### Conservative
Higher audit thresholds, stronger evidence requirements, more escalation.

### Overdrive
Activated when weak dimensions fall below adaptive thresholds.
Spawns one or more focused specialist passes on those weak dimensions.

## Conditional escalation

Human escalation should happen only when:
1. score gap between top candidates is narrow
2. uncertainty is high
3. project consequence is high
4. tradeoffs are strategic rather than technical
5. intent remains ambiguous after compilation

## Autonomy rule

The kernel should default to autonomy for routine or clearly scored situations.
It should escalate only when the decision genuinely benefits from human preference or authority.
