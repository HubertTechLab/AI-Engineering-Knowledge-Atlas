"""V2/V4 companion — semantic validation of the D-29 title collision allowlist.

The allowlist is intentionally narrow: each record binds one unpublished node
ID, its exact title, and an explicit set of Published document node IDs. No
pattern matching, wildcard or implicit approval is supported.
"""

from __future__ import annotations

import collections
import pathlib
from typing import Any

from .common import Report, load_registry
from .content_validator import split_frontmatter

ALLOWED_DECISIONS = {"D-29", "D-30"}
REQUIRED_FIELDS = (
    "collision_id",
    "unpublished_node_id",
    "exact_title",
    "permitted_published_node_ids",
    "rationale",
    "evidence_or_context",
    "approved_status",
    "created_at",
    "decision_reference",
)
PUBLISHABLE_STATUSES = {"Accepted", "Published"}


def _document_path(repo: pathlib.Path, documents: dict[str, pathlib.Path], node_id: str) -> pathlib.Path | None:
    if node_id in documents:
        return documents[node_id]
    matches = sorted((repo / "topics").glob(f"*/{node_id}.md"))
    return matches[0] if matches else None


def validate(
    repo: pathlib.Path,
    cfg: dict[str, Any],
    nodes: list[dict[str, Any]],
    documents: dict[str, pathlib.Path],
    report: Report,
) -> None:
    relative = cfg.get("registry_files", {}).get("title_collisions")
    if not relative:
        report.error("V4-reference", "title collision registry is not configured in config/build.yaml")
        return
    registry_path = repo / relative
    if not registry_path.is_file():
        report.error("V1-file", "title collision registry is missing", relative)
        return
    try:
        items = load_registry(repo, relative)
    except ValueError as exc:
        report.error("V4-reference", str(exc), relative)
        return

    node_by_id = {node["canonical_id"]: node for node in nodes}
    ids = [str(item.get("collision_id", "")) for item in items if isinstance(item, dict)]
    for collision_id, count in collections.Counter(ids).items():
        if collision_id and count > 1:
            report.error("V4-reference", f"duplicate collision_id ({count} records)", collision_id)

    seen_bindings: set[tuple[str, str]] = set()
    for index, item in enumerate(items):
        location = f"{relative} :: {item.get('collision_id', f'items[{index}]') if isinstance(item, dict) else f'items[{index}]'}"
        if not isinstance(item, dict):
            report.error("V2-schema", "allowlist record must be a mapping", location)
            continue
        missing = [field for field in REQUIRED_FIELDS if field not in item]
        if missing:
            report.error("V2-schema", f"missing required fields: {', '.join(missing)}", location)
            continue

        collision_id = item.get("collision_id")
        unpublished_id = item.get("unpublished_node_id")
        exact_title = item.get("exact_title")
        permitted = item.get("permitted_published_node_ids")

        if item.get("approved_status") != "Approved":
            report.error("V4-reference", "approved_status must be Approved", location)
        if item.get("decision_reference") not in ALLOWED_DECISIONS:
            report.error("V4-reference", "decision_reference must be D-29 or D-30", location)
        if not isinstance(exact_title, str) or not exact_title.strip():
            report.error("V4-reference", "exact_title must be a non-empty string", location)
            continue
        if any(token in exact_title for token in ("*", "?", ".*", ".+")):
            report.error("V4-reference", "wildcard or pattern-based titles are not permitted", location)
        if not all(isinstance(item.get(field), str) and item.get(field).strip() for field in ("rationale", "evidence_or_context")):
            report.error("V4-reference", "rationale and evidence_or_context must be non-empty strings", location)

        unpublished = node_by_id.get(unpublished_id)
        if unpublished is None:
            report.error("V4-reference", "unpublished_node_id does not exist in Node Registry", location)
        else:
            if exact_title != unpublished.get("name_zh"):
                report.error(
                    "V4-reference",
                    "exact_title does not exactly match the unpublished node name_zh",
                    location,
                )
            # D-29/D-30 exceptions are bound to an unpublished target. Once that
            # target advances to Accepted/Published through the approved content
            # lifecycle, the exception is naturally satisfied/expired: the title is
            # no longer in V6's excluded set, so the allowlist is never consulted
            # for it. Retain the approved historical record unchanged (do not
            # delete or rewrite D-29/D-30 records) and continue enforcing every
            # other semantic constraint, including permitted target publishability.

        binding = (str(unpublished_id), str(exact_title))
        if binding in seen_bindings:
            report.error("V4-reference", "duplicate exception for the same node and exact title", location)
        seen_bindings.add(binding)

        if not isinstance(permitted, list) or not permitted:
            report.error("V4-reference", "permitted_published_node_ids must be a non-empty list", location)
            continue
        if len(set(map(str, permitted))) != len(permitted):
            report.error("V4-reference", "permitted_published_node_ids contains duplicates", location)
        for published_id in permitted:
            published = node_by_id.get(published_id)
            if published is None:
                report.error("V4-reference", f"permitted published node does not exist: {published_id}", location)
                continue
            document_path = _document_path(repo, documents, str(published_id))
            if document_path is None:
                report.error("V4-reference", f"permitted document has no content file: {published_id}", location)
                continue
            frontmatter, _ = split_frontmatter(document_path.read_text(encoding="utf-8"))
            if not frontmatter or frontmatter.get("content_status") not in PUBLISHABLE_STATUSES:
                report.error(
                    "V4-reference",
                    f"permitted document is not currently publishable: {published_id}",
                    location,
                )