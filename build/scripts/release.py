"""Release metadata: build manifest (v2) and SHA-256 checksum.

Manifest v2 (D-22) makes every version identifier explicit and adds content
statistics plus Git provenance. Encryption and packaging are intentionally NOT
implemented here: D-24 keeps encryption deferred, and distribution packaging
lives in build/scripts/package.py.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys
from importlib import metadata
from typing import Any

import jsonschema

MANIFEST_VERSION = "2.0"
TOOL_NAME = "build.py"
RELEASE_TYPES = ("preview", "stable", "hotfix")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def collect_tool_versions() -> dict[str, str]:
    versions = {"python": sys.version.split()[0]}
    for package in ("PyYAML", "jsonschema", "markdown-it-py", "Jinja2"):
        try:
            versions[package] = metadata.version(package)
        except metadata.PackageNotFoundError:
            versions[package] = "not installed"
    return versions


def git_provenance(repo: pathlib.Path) -> dict[str, Any]:
    """Record which commit the build came from.

    ``dirty`` is reported honestly: an uncommitted worktree is a provenance
    warning, not something to hide.
    """

    def _run(*args: str) -> str | None:
        try:
            result = subprocess.run(
                ["git", *args],
                cwd=str(repo),
                capture_output=True,
                text=True,
                timeout=20,
            )
        except (OSError, subprocess.SubprocessError):
            return None
        if result.returncode != 0:
            return None
        return result.stdout.strip()

    commit = _run("rev-parse", "HEAD")
    status = _run("status", "--porcelain")
    return {
        "git_commit": commit,
        "git_dirty": None if status is None else bool(status),
    }


def build_manifest(
    *,
    atlas: dict[str, Any],
    versions: dict[str, Any],
    release_type: str,
    taxonomy_version: str,
    mode: str,
    build_date: str,
    build_id: str,
    artifact_path: pathlib.Path,
    artifact_bytes: bytes,
    counts: dict[str, int],
    content_stats: dict[str, Any],
    provenance: dict[str, Any],
    search_entries: int,
    included_ids: list[str],
    excluded_ids: list[str],
    source_counts: dict[str, int],
    notes: list[str],
) -> dict[str, Any]:
    return {
        "manifest_version": MANIFEST_VERSION,
        "release": {
            "atlas_version": versions["atlas_version"],
            "release_type": release_type,
            "roadmap_version": versions["roadmap_version"],
            "node_specification_version": versions["node_specification_version"],
            "registry_version": versions["registry_version"],
            "registry_schema_version": versions["registry_schema_version"],
            "taxonomy_version": taxonomy_version,
            "content_template_version": versions["content_template_version"],
            "mode": mode,
            "build_date": build_date,
            "build_id": build_id,
        },
        "content": {
            "published_documents": content_stats["published_documents"],
            "published_modules": content_stats["published_modules"],
            "published_topics": content_stats["published_topics"],
            "unpublished_modules": content_stats["unpublished_modules"],
            "content_versions": content_stats["content_versions"],
        },
        "provenance": {
            "git_commit": provenance.get("git_commit"),
            "git_dirty": provenance.get("git_dirty"),
        },
        "build": {
            "tool": TOOL_NAME,
            "tool_versions": collect_tool_versions(),
            "source_validation": source_counts,
        },
        "coverage": {
            "tracks": counts["tracks"],
            "modules_total": counts["modules_total"],
            "modules_with_content": counts["modules_with_content"],
            "search_entries": search_entries,
            "included_node_ids": sorted(included_ids),
            "excluded_node_ids": sorted(excluded_ids),
        },
        "artifact": {
            "filename": artifact_path.name,
            "bytes": len(artifact_bytes),
            "sha256": sha256_bytes(artifact_bytes),
            "encoding": "utf-8",
            "standalone": True,
            "embedding": ["css", "javascript", "search-index"],
        },
        "validation": {
            "source_v1_v5": "passed",
            "artifact_v6": "passed",
        },
        "notes": notes,
    }


def load_manifest_schema(repo: pathlib.Path) -> dict[str, Any]:
    return json.loads((repo / "schemas" / "manifest.schema.json").read_text(encoding="utf-8"))


def validate_manifest(manifest: dict[str, Any], repo: pathlib.Path) -> None:
    jsonschema.validate(instance=manifest, schema=load_manifest_schema(repo))


def write_manifest(path: pathlib.Path, manifest: dict[str, Any]) -> pathlib.Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=False) + "\n",
        encoding="utf-8",
    )
    return path


def write_checksum(artifact_path: pathlib.Path, digest: str) -> pathlib.Path:
    sidecar = artifact_path.with_suffix(artifact_path.suffix + ".sha256")
    sidecar.write_text(f"{digest}  {artifact_path.name}\n", encoding="utf-8")
    return sidecar