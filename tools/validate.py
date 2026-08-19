#!/usr/bin/env python3
"""Validate the repo's YAML state files against the JSON schemas.

Kernel templates (kernel/templates/) are scaffolds with intentionally empty
values and are not validated. The worked example project is the canonical
example of every schema and must always validate.

Usage: python3 tools/validate.py
Exit code 0 = all valid, 1 = at least one failure.
"""

import json
import sys
import warnings
from pathlib import Path

import yaml

with warnings.catch_warnings():
    warnings.simplefilter("ignore", DeprecationWarning)
    from jsonschema import Draft7Validator, RefResolver

REPO = Path(__file__).resolve().parent.parent
SCHEMAS = REPO / "schemas"


def load_schema(name):
    return json.loads((SCHEMAS / name).read_text())


def validate(data_path, schema_name, fragment=None, item_key=None):
    """Validate one YAML file (or each item of a list under item_key)."""
    schema = load_schema(schema_name)
    if fragment:
        for part in fragment.split("/"):
            schema = schema[part]
    resolver = RefResolver(base_uri=SCHEMAS.as_uri() + "/", referrer=schema)
    validator = Draft7Validator(schema, resolver=resolver)

    data = yaml.safe_load(data_path.read_text())
    targets = data[item_key] if item_key else [data]
    label = data_path.relative_to(REPO)

    ok = True
    for i, target in enumerate(targets):
        errors = sorted(validator.iter_errors(target), key=lambda e: list(e.absolute_path))
        for err in errors:
            loc = "/".join(str(p) for p in err.absolute_path) or "<root>"
            suffix = f"[{item_key}[{i}]]" if item_key else ""
            print(f"FAIL {label}{suffix} at {loc}: {err.message}")
            ok = False
    if ok:
        print(f"ok   {label} ({schema_name}" + (f" x{len(targets)} items" if item_key else "") + ")")
    return ok


def main():
    checks = []
    for project in sorted((REPO / "projects").iterdir()):
        if not project.is_dir():
            continue
        intent = project / "input" / "intent.yaml"
        if intent.exists():
            checks.append((intent, "intent.schema.json", None, None))
        sm = project / "working" / "success_model.yaml"
        if sm.exists():
            checks.append((sm, "success_model.schema.json", None, None))
        cands = project / "working" / "candidate_architectures.yaml"
        if cands.exists():
            checks.append((cands, "candidate_architecture.schema.json", None, "candidates"))
        pkg = project / "output" / "final_system_package.yaml"
        if pkg.exists():
            checks.append((pkg, "canonical_system_package.schema.json", None, None))

    if not checks:
        print("No project state files found to validate.")
        return 1

    ok = all([validate(*c) for c in checks])
    print("\nAll valid." if ok else "\nValidation FAILED.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
