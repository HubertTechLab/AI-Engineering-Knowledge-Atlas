"""V1 - File validation.

Checks that required files and directories exist, that every content document
corresponds to a registry node, and that document paths follow the accepted
Canonical ID convention.
"""

from __future__ import annotations

import pathlib
import re
from typing import Any

from .common import Report, module_document_path

NODE_ID_PATTERN = re.compile(r"^KA-N-[0-9]{6}$")


def validate(repo: pathlib.Path, cfg: dict[str, Any], nodes: list[dict[str, Any]], report: Report) -> dict[str, pathlib.Path]:
    """Return a mapping of node id -> existing module document path."""
    _check_required_files(repo, cfg, report)
    _check_track_directories(repo, cfg, report)
    documents = _check_module_documents(repo, cfg, nodes, report)
    _check_pilot_documents(repo, cfg, documents, report)
    _check_topic_documents(repo, cfg, nodes, report)
    return documents


def _check_required_files(repo: pathlib.Path, cfg: dict[str, Any], report: Report) -> None:
    for relative in cfg["required_files"]:
        if not (repo / relative).is_file():
            report.error("V1-file", "required file is missing", relative)


def _check_track_directories(repo: pathlib.Path, cfg: dict[str, Any], report: Report) -> None:
    for track_id, relative in cfg["track_directories"].items():
        track_dir = repo / relative
        if not track_dir.is_dir():
            report.error("V1-file", "track directory is missing", f"{track_id} -> {relative}")
            continue
        if cfg["validation"].get("require_track_readme", True) and not (track_dir / "README.md").is_file():
            report.error("V1-file", "track README.md is missing", relative)
        if not (track_dir / "modules").is_dir():
            report.error("V1-file", "track modules/ directory is missing", relative)


def _check_module_documents(
    repo: pathlib.Path,
    cfg: dict[str, Any],
    nodes: list[dict[str, Any]],
    report: Report,
) -> dict[str, pathlib.Path]:
    node_by_id = {node["canonical_id"]: node for node in nodes}
    documents: dict[str, pathlib.Path] = {}

    for path in sorted((repo / cfg["paths"]["tracks_dir"]).glob("*/modules/*.md")):
        relative = path.relative_to(repo).as_posix()
        stem = path.stem

        if not NODE_ID_PATTERN.match(stem):
            report.error("V1-file", "module document name is not a Canonical ID", relative)
            continue

        node = node_by_id.get(stem)
        if node is None:
            report.error("V1-file", "module document has no registry node", relative)
            continue
        if node["node_type"] != "Module":
            report.error("V1-file", f"module document points at a {node['node_type']} node", relative)
            continue

        expected = module_document_path(repo, cfg, node)
        if path.resolve() != expected.resolve():
            report.error(
                "V1-file",
                "module document is not in the directory of its parent Track",
                f"{relative} -> expected {expected.relative_to(repo).as_posix()}",
            )
            continue

        if stem in documents:
            report.error("V1-file", "node has more than one module document", relative)
            continue

        documents[stem] = path

    return documents


def _check_pilot_documents(
    repo: pathlib.Path,
    cfg: dict[str, Any],
    documents: dict[str, pathlib.Path],
    report: Report,
) -> None:
    for node_id in cfg.get("pilot", {}).get("module_documents", []):
        if node_id not in documents:
            report.error("V1-file", "pilot node is missing its module document", node_id)


def _check_topic_documents(
    repo: pathlib.Path,
    cfg: dict[str, Any],
    nodes: list[dict[str, Any]],
    report: Report,
) -> None:
    topics_dir = repo / cfg["paths"]["topics_dir"]
    if not topics_dir.is_dir():
        return

    node_by_id = {node["canonical_id"]: node for node in nodes}

    for directory in sorted(topics_dir.iterdir()):
        if not directory.is_dir():
            continue
        relative_dir = directory.relative_to(repo).as_posix()
        parent = node_by_id.get(directory.name)
        if parent is None:
            report.error("V1-file", "topic directory does not match any node", relative_dir)
            continue
        if parent["node_type"] != "Module":
            report.error("V1-file", "topic directory parent must be a Module", relative_dir)
            continue

        for path in sorted(directory.glob("*.md")):
            relative = path.relative_to(repo).as_posix()
            node = node_by_id.get(path.stem)
            if node is None:
                report.error("V1-file", "topic document has no registry node", relative)
            elif node["node_type"] != "Topic":
                report.error("V1-file", f"topic document points at a {node['node_type']} node", relative)
            elif node["parent_id"] != directory.name:
                report.error("V1-file", "topic document is filed under the wrong Module", relative)