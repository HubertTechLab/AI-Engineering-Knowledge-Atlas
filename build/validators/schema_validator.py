"""V2 - Schema validation against JSON Schema Draft 2020-12."""

from __future__ import annotations

import pathlib
from typing import Any

import jsonschema

from .common import Report, load_json, load_yaml

REGISTRY_SCHEMA_PAIRS = (
    ("nodes", "nodes"),
    ("resources", "resources"),
    ("relationships", "relationships"),
    ("resource_links", "resource_links"),
    ("taxonomy", "taxonomy"),
    ("taxonomy_events", "taxonomy_events"),
    ("title_collisions", "title_collisions"),
)


def validate(repo: pathlib.Path, cfg: dict[str, Any], report: Report) -> None:
    for registry_key, schema_key in REGISTRY_SCHEMA_PAIRS:
        registry_rel = cfg["registry_files"][registry_key]
        schema_rel = cfg["schema_files"][schema_key]
        _validate_registry(repo, registry_rel, schema_rel, report)


def _validate_registry(repo: pathlib.Path, registry_rel: str, schema_rel: str, report: Report) -> None:
    schema_path = repo / schema_rel
    registry_path = repo / registry_rel

    if not schema_path.is_file() or not registry_path.is_file():
        # Missing files are already reported by V1; avoid duplicate noise.
        return

    schema = load_json(schema_path)
    try:
        validator = jsonschema.Draft202012Validator(
            schema,
            format_checker=jsonschema.Draft202012Validator.FORMAT_CHECKER,
        )
        validator.check_schema(schema)
    except jsonschema.SchemaError as exc:
        report.error("V2-schema", f"invalid JSON Schema: {exc.message}", schema_rel)
        return

    document = load_yaml(registry_path)
    if not isinstance(document, dict):
        report.error("V2-schema", "top level must be a mapping", registry_rel)
        return

    schema_version = document.get("schema_version")
    if not isinstance(schema_version, str) or not schema_version:
        report.error("V2-schema", "schema_version must be a non-empty string", registry_rel)

    items = document.get("items")
    if not isinstance(items, list):
        report.error("V2-schema", "items must be a list", registry_rel)
        return

    for index, item in enumerate(items):
        identifier = item.get("canonical_id") or item.get("resource_id") or item.get("relationship_id") \
            or item.get("link_id") or item.get("event_id") or item.get("collision_id") or item.get("taxonomy_version") or f"items[{index}]"
        for error in sorted(validator.iter_errors(item), key=lambda err: list(err.absolute_path)):
            pointer = "/".join(str(part) for part in error.absolute_path) or "<record>"
            report.error(
                "V2-schema",
                f"{error.message} (field: {pointer})",
                f"{registry_rel} :: {identifier}",
            )