
# Storage and Repo Model

## Principle

Markdown is the human readable interface.
Structured files are the machine readable state.

## Why hybrid

Markdown is ideal for:
1. methodology
2. agent roles
3. phase logic
4. readable blueprints
5. explanatory material

YAML and JSON are ideal for:
1. state transfer
2. candidate objects
3. scoring artifacts
4. manifests
5. audit vectors
6. package persistence

## Storage categories

### Kernel storage

Static, reusable, repo level knowledge:
1. principles
2. phases
3. agent roles
4. templates
5. schemas
6. routing rules

### Project storage

Dynamic, per project state:
1. input
2. working state
3. outputs
4. final package
5. archived snapshots

## Source of truth rule

Within a project, the package YAML is the canonical source of truth.
All human oriented markdown outputs should either derive from or reference that package.
