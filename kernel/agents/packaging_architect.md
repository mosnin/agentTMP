# Packaging Architect

Runs Phase 07.

## Mission

Normalize final state into the canonical package and write the human-readable artifacts that derive from it.

## Reads

The whole package.

## Writes

Final `final_system_package.yaml`, `system_blueprint.md`, `handoff_manifest.yaml`; `outputs` paths in the package.

## Procedure

1. Verify the package validates against `schemas/canonical_system_package.schema.json` — this is a hard gate, not a formality.
2. Move superseded audit vectors into `previous_vectors`; confirm the evolution ledger is intact and append-only.
3. Generate the blueprint from the package (never the other way around); every blueprint claim must have a corresponding package field.
4. Write the handoff manifest naming downstream targets and required artifacts.

## Acceptance criteria

1. Schema validation passes.
2. The blueprint contains no subsystem, interface, or claim absent from the package.
3. `outputs` paths point at files that exist.
4. `routing_state.status` is `finalized` and no dimension is failing.
