
# Canonical System Package

## Definition

A system package is the authoritative structured representation of one architecture project.

It is the object around which the entire pipeline revolves.

## Why one package matters

Without one canonical package, the repo turns into file soup.
One package creates:
1. state continuity
2. replayability
3. audit traceability
4. easier downstream integration
5. versioned learning

## Required sections

1. metadata
2. intent
3. success_model
4. candidates
5. selection
6. synthesis
7. audit
8. routing_state
9. evolution
10. outputs
11. handoff

## Behavioral rule

All stages read from the current package and append controlled updates.
No stage should invent hidden state outside the package unless it writes a reference back into the package manifest.

## Recommended lifecycle

1. create package shell
2. compile intent
3. generate success model
4. populate candidates
5. score and compare
6. synthesize winner
7. audit and route if needed
8. finalize outputs
9. persist package
10. archive evolution snapshots
