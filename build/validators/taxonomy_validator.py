"""V3 - Identity and taxonomy validation.

Covers uniqueness, parent type rules, cycle detection, baseline counts,
display-code prefixes and merge targets. Hierarchy is read from parent_id only;
domain_id and track_id are derived on the fly and never stored.
"""

from __future__ import annotations

import collections
import pathlib
from typing import Any

from .common import Report

ALLOWED_PARENT = {
    "Domain": {None},
    "Track": {"Domain"},
    "Module": {"Track"},
    "Topic": {"Module"},
    "Subtopic": {"Topic"},
}


def validate(
    repo: pathlib.Path,
    cfg: dict[str, Any],
    nodes: list[dict[str, Any]],
    taxonomy_items: list[dict[str, Any]],
    report: Report,
) -> None:
    by_id = {node["canonical_id"]: node for node in nodes}
    _check_unique_ids(nodes, report)
    _check_unique_display_codes(nodes, report)
    _check_parent_types(nodes, by_id, report)
    _check_no_cycles(nodes, by_id, report)
    _check_baseline_counts(nodes, cfg, report)
    _check_display_code_prefix(nodes, by_id, report)
    _check_merge_targets(nodes, by_id, report)
    _check_taxonomy_metadata(taxonomy_items, report)


def derive_domain_track(node: dict[str, Any], by_id: dict[str, dict[str, Any]]) -> tuple[str | None, str | None]:
    """Derive (domain_id, track_id) from the parent chain instead of storing them."""
    seen: set[str] = set()
    current = node
    track_id: str | None = None
    while current is not None and current["canonical_id"] not in seen:
        seen.add(current["canonical_id"])
        if current["node_type"] == "Track":
            track_id = current["canonical_id"]
        if current["node_type"] == "Domain":
            return current["canonical_id"], track_id
        parent_id = current.get("parent_id")
        current = by_id.get(parent_id) if parent_id else None
    return None, track_id


def _check_unique_ids(nodes: list[dict[str, Any]], report: Report) -> None:
    counter = collections.Counter(node["canonical_id"] for node in nodes)
    for node_id, count in counter.items():
        if count > 1:
            report.error("V3-identity", f"duplicate canonical_id ({count} records)", node_id)


def _check_unique_display_codes(nodes: list[dict[str, Any]], report: Report) -> None:
    counter = collections.Counter(node["display_code"] for node in nodes)
    for code, count in counter.items():
        if count > 1:
            report.error("V3-identity", f"duplicate display_code ({count} records)", code)


def _check_parent_types(
    nodes: list[dict[str, Any]],
    by_id: dict[str, dict[str, Any]],
    report: Report,
) -> None:
    domains = [node for node in nodes if node["node_type"] == "Domain"]
    if len(domains) != 1:
        report.critical("V3-identity", f"expected exactly 1 Domain, found {len(domains)}")

    for node in nodes:
        parent_id = node.get("parent_id")
        node_type = node["node_type"]

        if node_type == "Domain":
            if parent_id is not None:
                report.error("V3-identity", "Domain parent_id must be null", node["canonical_id"])
            continue

        if parent_id is None:
            report.error("V3-identity", f"{node_type} must have a parent_id", node["canonical_id"])
            continue

        if parent_id == node["canonical_id"]:
            report.error("V3-identity", "node cannot be its own parent", node["canonical_id"])
            continue

        parent = by_id.get(parent_id)
        if parent is None:
            report.error("V3-identity", "parent_id does not resolve to a node", f"{node['canonical_id']} -> {parent_id}")
            continue

        if parent["node_type"] not in ALLOWED_PARENT[node_type]:
            allowed = ", ".join(sorted(str(item) for item in ALLOWED_PARENT[node_type]))
            report.error(
                "V3-identity",
                f"{node_type} parent must be {allowed}, found {parent['node_type']}",
                f"{node['canonical_id']} -> {parent_id}",
            )


def _check_no_cycles(
    nodes: list[dict[str, Any]],
    by_id: dict[str, dict[str, Any]],
    report: Report,
) -> None:
    for node in nodes:
        seen: list[str] = []
        current = node
        while current is not None and current.get("parent_id"):
            current_id = current["canonical_id"]
            if current_id in seen:
                report.error("V3-identity", "parent chain contains a cycle", " -> ".join(seen + [current_id]))
                break
            seen.append(current_id)
            current = by_id.get(current["parent_id"])


def _check_baseline_counts(nodes: list[dict[str, Any]], cfg: dict[str, Any], report: Report) -> None:
    actual = collections.Counter(node["node_type"] for node in nodes)
    for node_type, expected in cfg["expected_counts"].items():
        found = actual.get(node_type, 0)
        if found != expected:
            report.critical(
                "V3-taxonomy",
                f"{node_type} count {found} deviates from the accepted baseline {expected}",
                "registry/nodes.yaml",
            )


def _check_display_code_prefix(
    nodes: list[dict[str, Any]],
    by_id: dict[str, dict[str, Any]],
    report: Report,
) -> None:
    for node in nodes:
        if node["node_type"] != "Module":
            continue
        parent = by_id.get(node["parent_id"])
        if parent is None or parent["node_type"] != "Track":
            continue
        if not node["display_code"].startswith(f"{parent['display_code']}."):
            report.error(
                "V3-taxonomy",
                f"module display_code should start with '{parent['display_code']}.'",
                f"{node['canonical_id']} :: {node['display_code']}",
            )


def _check_merge_targets(
    nodes: list[dict[str, Any]],
    by_id: dict[str, dict[str, Any]],
    report: Report,
) -> None:
    for node in nodes:
        target = node.get("merged_into")
        if node["status"] == "Merged":
            if not target:
                report.error("V3-identity", "Merged node must declare merged_into", node["canonical_id"])
            elif target not in by_id:
                report.error("V3-identity", "merged_into does not resolve", f"{node['canonical_id']} -> {target}")
            elif target == node["canonical_id"]:
                report.error("V3-identity", "merged_into cannot point at itself", node["canonical_id"])
        elif target is not None:
            report.error("V3-identity", "merged_into must be null unless status is Merged", node["canonical_id"])


def _check_taxonomy_metadata(taxonomy_items: list[dict[str, Any]], report: Report) -> None:
    if len(taxonomy_items) != 1:
        report.error("V3-taxonomy", f"expected exactly 1 taxonomy metadata record, found {len(taxonomy_items)}")
        return
    record = taxonomy_items[0]
    if record.get("status") != "Active":
        report.warning("V3-taxonomy", f"taxonomy metadata status is {record.get('status')}", record.get("taxonomy_version", ""))