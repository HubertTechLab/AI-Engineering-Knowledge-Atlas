"""V4 - Reference integrity validation.

Checks cross-registry endpoints, duplicate relationships and links, self
references, and Canonical ID references inside Markdown content.
"""

from __future__ import annotations

import collections
import pathlib
import re
from typing import Any

from .common import Report

NODE_REF = re.compile(r"KA-N-[0-9]{6}")
RESOURCE_REF = re.compile(r"KA-R-[0-9]{6}")

DIRECTED_TYPES = {"Depends-On", "Applied-In", "Implements", "Extends", "Replaces"}
UNDIRECTED_TYPES = {"Related-To"}


def validate(
    repo: pathlib.Path,
    cfg: dict[str, Any],
    nodes: list[dict[str, Any]],
    resources: list[dict[str, Any]],
    relationships: list[dict[str, Any]],
    links: list[dict[str, Any]],
    events: list[dict[str, Any]],
    documents: dict[str, pathlib.Path],
    report: Report,
) -> None:
    node_ids = {node["canonical_id"] for node in nodes}
    resource_ids = {resource["resource_id"] for resource in resources}
    _validate_resources(resources, report)
    _validate_relationships(relationships, node_ids, report)
    _validate_links(links, node_ids, resource_ids, report)
    _validate_events(events, node_ids, report)
    _validate_content_references(repo, documents, node_ids, resource_ids, report)


def _duplicates(values: list[str]) -> list[tuple[str, int]]:
    counter = collections.Counter(values)
    return [(value, count) for value, count in counter.items() if count > 1]


def _validate_resources(resources: list[dict[str, Any]], report: Report) -> None:
    for resource_id, count in _duplicates([item["resource_id"] for item in resources]):
        report.error("V4-reference", f"duplicate resource_id ({count} records)", resource_id)


def _validate_relationships(
    relationships: list[dict[str, Any]],
    node_ids: set[str],
    report: Report,
) -> None:
    for relationship_id, count in _duplicates([item["relationship_id"] for item in relationships]):
        report.error("V4-reference", f"duplicate relationship_id ({count} records)", relationship_id)

    seen: dict[tuple[str, str, str], str] = {}
    for item in relationships:
        source = item["source_node_id"]
        target = item["target_node_id"]
        rel_type = item["relationship_type"]
        location = item["relationship_id"]

        if source not in node_ids:
            report.error("V4-reference", "source_node_id does not resolve", f"{location} -> {source}")
        if target not in node_ids:
            report.error("V4-reference", "target_node_id does not resolve", f"{location} -> {target}")
        if source == target:
            report.error("V4-reference", "relationship endpoints must differ", location)

        if rel_type in UNDIRECTED_TYPES and item["direction"] != "Undirected":
            report.error("V4-reference", f"{rel_type} must be Undirected", location)
        if rel_type in DIRECTED_TYPES and item["direction"] != "Directed":
            report.error("V4-reference", f"{rel_type} must be Directed", location)

        if rel_type in UNDIRECTED_TYPES:
            key = (rel_type, *sorted((source, target)))
        else:
            key = (rel_type, source, target)

        if key in seen:
            report.error("V4-reference", f"duplicate relationship semantics (same as {seen[key]})", location)
        else:
            seen[key] = location


def _validate_links(
    links: list[dict[str, Any]],
    node_ids: set[str],
    resource_ids: set[str],
    report: Report,
) -> None:
    for link_id, count in _duplicates([item["link_id"] for item in links]):
        report.error("V4-reference", f"duplicate link_id ({count} records)", link_id)

    seen: dict[tuple[str, str, str], str] = {}
    for item in links:
        location = item["link_id"]
        if item["resource_id"] not in resource_ids:
            report.error("V4-reference", "resource_id does not resolve", f"{location} -> {item['resource_id']}")
        if item["node_id"] not in node_ids:
            report.error("V4-reference", "node_id does not resolve", f"{location} -> {item['node_id']}")

        key = (item["resource_id"], item["node_id"], item["link_type"])
        if key in seen:
            report.error("V4-reference", f"duplicate resource link (same as {seen[key]})", location)
        else:
            seen[key] = location


def _validate_events(events: list[dict[str, Any]], node_ids: set[str], report: Report) -> None:
    for event_id, count in _duplicates([item["event_id"] for item in events]):
        report.error("V4-reference", f"duplicate event_id ({count} records)", event_id)

    for item in events:
        for node_id in item["affected_node_ids"]:
            if node_id not in node_ids:
                report.error("V4-reference", "affected_node_id does not resolve", f"{item['event_id']} -> {node_id}")


def _validate_content_references(
    repo: pathlib.Path,
    documents: dict[str, pathlib.Path],
    node_ids: set[str],
    resource_ids: set[str],
    report: Report,
) -> None:
    for _, path in sorted(documents.items()):
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(repo).as_posix()
        for match in sorted(set(NODE_REF.findall(text))):
            if match not in node_ids:
                report.error("V4-reference", "content references an unknown node", f"{relative} -> {match}")
        for match in sorted(set(RESOURCE_REF.findall(text))):
            if match not in resource_ids:
                report.error("V4-reference", "content references an unknown resource", f"{relative} -> {match}")