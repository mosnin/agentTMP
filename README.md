
# Universal Systems Kernel

A pure general purpose systems architecture engine.

This repository defines a universal kernel for turning intent into world class system packages. It does not encode domain specific playbooks. It does not assume software, logistics, medicine, operations, real estate, manufacturing, or any other field. It operates at the level of system structure, system search, system audit, and system packaging.

## Core thesis

The kernel should not know how to solve every domain problem.

The kernel should know how to design any system correctly.

That means the kernel focuses on:
1. intent extraction
2. success model generation
3. architecture search
4. comparative reasoning
5. structural synthesis
6. audit with measurable deltas
7. targeted rerouting
8. canonical packaging
9. evolution tracking

## What this repo is

This repo is:
1. a methodology
2. an architecture engine design
3. a set of phase specs
4. a set of agent role specs
5. a schema system for canonical state
6. a runtime routing model
7. a packaging model for downstream builders and operators

## What this repo is not

This repo is not:
1. a domain pack library
2. a software only framework
3. a generic checklist collection
4. a one pass prompt
5. a static blueprint writer

## Folder map

```text
docs/        methodology narrative
kernel/
  principles/  system primitives, design laws, world class standard
  phases/      the 7-phase pipeline specs
  agents/      agent role specs (mission, reads/writes, acceptance criteria)
  templates/   YAML scaffolds for project state
runtime/     controller loop, threshold + reroute logic, modes, escalation
schemas/     JSON Schemas for all machine-readable state
audits/      scoring procedure, backbone dimensions, reroute mapping, ledger
manifests/   repo + build order manifests
projects/    per-project state; example_general_project is the worked example
tools/       validate.py — validates project YAML against the schemas
```

## Where the mechanisms live

The three load-bearing mechanisms are specified operationally, not just named:

1. **Audit scoring** — `audits/confidence_vector.md`: rubric criteria, evidence tiers, and the exact formulas for score, evidence, uncertainty, delta, and status.
2. **Thresholds and rerouting** — `runtime/threshold_logic.md`: deterministic threshold derivation, pass gates by consequence level, the reroute trigger algorithm, and loop limits.
3. **Hybridization** — `kernel/phases/04_comparative_reasoning.md`: weighted ranking and the six-step graft procedure (deficit → donor → named mechanism → compatibility check → record → re-rank).

## Validation

Every project state file must validate against the schemas:

```bash
pip install jsonschema pyyaml
python3 tools/validate.py
```

CI runs the same check on every push (`.github/workflows/validate.yml`). The worked example under `projects/example_general_project/` is the canonical example of every schema, including a full two-iteration audit with one recorded reroute.

## Single source of truth

The canonical source of truth for each project is one YAML system package.

Markdown files explain the kernel.
YAML and JSON files hold machine readable state and package structure.

## Build philosophy

1. keep the kernel general
2. keep structural cognition separate from domain cognition
3. search across architecture space before selecting
4. score with evidence and uncertainty, not confidence alone
5. reroute selectively, not blindly
6. preserve an evolution ledger so the system remembers how it changed
7. produce packages that downstream layers can build, run, and evolve

## License

MIT — see `LICENSE`.
