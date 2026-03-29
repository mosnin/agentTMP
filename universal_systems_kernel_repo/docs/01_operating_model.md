
# Operating Model

The kernel is a staged system compiler with selective recursion.

## High level flow

1. Intent Compiler
2. Success Model Generator
3. Architecture Search
4. Comparative Reasoning
5. Structural Synthesis
6. Audit and Routing
7. Packaging

Each stage has:
1. responsibilities
2. inputs
3. outputs
4. fail conditions
5. routing hooks

## Why stages instead of one loop

A one pass or freeform loop tends to collapse search, evaluation, and packaging into one messy behavior.
Staging preserves:
1. real exploration
2. explicit tradeoff reasoning
3. local correction
4. measurable improvement
5. cleaner state transitions

## Two kinds of iteration

### Exploratory iteration

Used before a winning architecture exists.
Goal:
1. generate genuinely different structural theses
2. compare them against the success model
3. avoid premature anchoring

### Corrective iteration

Used after a candidate or winner already exists.
Goal:
1. repair specific weaknesses
2. reduce brittleness
3. raise audit scores
4. preserve useful structure while fixing defects

## Routing rule

If a stage fails audit, the kernel should route the package back to the shallowest stage capable of resolving the defect.

Examples:
1. weak alternatives route back to Architecture Search
2. bad tradeoff analysis routes back to Comparative Reasoning
3. weak interfaces route back to Structural Synthesis
4. low coherence routes back to the stage that introduced conflict
5. weak evidence routes back to Audit for stronger substantiation

## Decision styles

The kernel supports:
1. autonomous progression
2. conditional human escalation
3. conservative mode
4. aggressive search mode

Human escalation is not a permanent gate.
It is triggered only when uncertainty, consequence, or strategic ambiguity crosses a threshold.
