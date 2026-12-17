"""Build CLI: Registry + Markdown -> validated single-file HTML.

Pipeline:
    source validation (V1-V5, reused from validate.py)
    -> content selection by build profile
    -> Markdown rendering with Canonical ID linkification
    -> navigation / TOC / search index generation
    -> single-file HTML assembly
    -> manifest + SHA-256
    -> V6 artifact validation

Usage:
    python build/scripts/build.py --mode development
    python build/scripts/build.py --mode production --build-date 2026-12-15T00:00:00Z
"""

from __future__ import annotations

import argparse
import dataclasses
import datetime as dt
import json
import pathlib
import sys
from typing import Any

BUILD_DIR = pathlib.Path(__file__).resolve().parents[1]
REPO_ROOT = BUILD_DIR.parent
SCRIPTS_DIR = BUILD_DIR / "scripts"
for entry in (str(BUILD_DIR), str(SCRIPTS_DIR)):
    if entry not in sys.path:
        sys.path.insert(0, entry)

import assemble  # noqa: E402
import release  # noqa: E402
import validate as validate_cli  # noqa: E402
from validators import artifact_validator  # noqa: E402
from validators.artifact_validator import ArtifactExpectation  # noqa: E402
from validators.common import Report, load_config, load_registry, load_yaml  # noqa: E402

MODES = ("development", "validation", "production")

OUTPUT_PATHS = {
    "development": "dist/dev/AI-Engineering-Knowledge-Atlas.dev.html",
    "validation": "dist/validation/AI-Engineering-Knowledge-Atlas.validation.html",
    "production": "dist/AI-Engineering-Knowledge-Atlas.html",
}

DEV_NOTICE = "开发构建：包含 Draft / In Review 内容，仅供本地预览，不可分发。"
EMPTY_NOTICE = "当前没有通过内容验收的 Module 正文，本产物仅包含分类骨架。"


@dataclasses.dataclass
class BuildResult:
    mode: str
    ok: bool
    html_path: pathlib.Path
    manifest_path: pathlib.Path
    digest: str
    counts: dict[str, int]
    search_entries: int
    included_ids: list[str]
    excluded_ids: list[str]
    source_report: Report
    artifact_report: Report
    expectation: ArtifactExpectation

    def summary(self) -> dict[str, Any]:
        return {
            "mode": self.mode,
            "ok": self.ok,
            "artifact": str(self.html_path),
            "manifest": str(self.manifest_path),
            "sha256": self.digest,
            "counts": self.counts,
            "search_entries": self.search_entries,
            "included_node_ids": self.included_ids,
            "excluded_node_ids": self.excluded_ids,
            "source_issues": self.source_report.counts(),
            "artifact_issues": self.artifact_report.counts(),
        }


class BuildAborted(RuntimeError):
    def __init__(self, message: str, report: Report):
        super().__init__(message)
        self.report = report


def resolve_build_date(value: str | None) -> dt.datetime:
    if value:
        parsed = dt.datetime.fromisoformat(value.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.astimezone(dt.timezone.utc).replace(microsecond=0)

    import os

    epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if epoch:
        return dt.datetime.fromtimestamp(int(epoch), tz=dt.timezone.utc).replace(microsecond=0)

    return dt.datetime.now(tz=dt.timezone.utc).replace(microsecond=0)


def format_build_date(value: dt.datetime) -> str:
    return value.strftime("%Y-%m-%dT%H:%M:%SZ")


def resolve_taxonomy_version(repo: pathlib.Path) -> str:
    """Read taxonomy_version from its single source of truth (registry/taxonomy.yaml)."""
    registry = load_yaml(repo / "registry" / "taxonomy.yaml")
    items = registry.get("items") or []
    if not items or "taxonomy_version" not in items[0]:
        raise ValueError("registry/taxonomy.yaml does not declare taxonomy_version")
    return str(items[0]["taxonomy_version"])


def published_content_stats(repo: pathlib.Path, nodes: list[dict[str, Any]]) -> dict[str, Any]:
    """Count published documents from their frontmatter, independent of build mode.

    D-22 asks for a truthful content disclosure: a document counts as published
    only when its own frontmatter says so, not because a dev build happens to
    include it.
    """
    from validators.content_validator import split_frontmatter

    node_types = {node["canonical_id"]: node["node_type"] for node in nodes}
    published_modules = 0
    published_topics = 0
    versions: dict[str, int] = {}
    paths = list(repo.glob("tracks/**/modules/KA-N-*.md")) + list(repo.glob("topics/**/KA-N-*.md"))
    for path in paths:
        frontmatter, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        if not frontmatter or frontmatter.get("content_status") != "Published":
            continue
        node_type = node_types.get(path.stem)
        if node_type == "Module":
            published_modules += 1
        elif node_type == "Topic":
            published_topics += 1
        else:
            continue
        version = str(frontmatter.get("content_version", ""))
        versions[version] = versions.get(version, 0) + 1

    modules_total = sum(1 for node in nodes if node["node_type"] == "Module")
    return {
        "published_documents": published_modules + published_topics,
        "published_modules": published_modules,
        "published_topics": published_topics,
        "unpublished_modules": modules_total - published_modules,
        "content_versions": dict(sorted(versions.items())),
    }


def output_path_for(repo: pathlib.Path, mode: str, override: str | None) -> pathlib.Path:
    if override:
        return pathlib.Path(override).resolve()
    return repo / OUTPUT_PATHS[mode]


def build(
    repo: pathlib.Path,
    mode: str,
    build_date: dt.datetime | None = None,
    output_override: str | None = None,
) -> BuildResult:
    if mode not in MODES:
        raise ValueError(f"unknown build mode: {mode}")

    cfg = load_config(repo)
    atlas_config = load_yaml(repo / "config" / "atlas.yaml")
    profile = assemble.load_mode_profile(repo, mode)

    source_report = validate_cli.run(repo, mode)
    if source_report.blocking:
        raise BuildAborted("source validation failed; build aborted", source_report)

    nodes = load_registry(repo, cfg["registry_files"]["nodes"])
    title_collisions = load_registry(repo, cfg["registry_files"]["title_collisions"])
    selection = assemble.select_content(repo, cfg, profile, nodes)
    tracks = assemble.build_track_view(nodes, selection)
    nav_html = assemble.build_navigation(tracks)
    search_entries = assemble.build_search_entries(tracks, selection)
    counts = assemble.counts_for(nodes, selection)

    when = build_date or resolve_build_date(None)
    build_date_text = format_build_date(when)
    build_id = f"{mode}-{atlas_config['versions']['atlas_version']}-{when.strftime('%Y%m%dT%H%M%SZ')}"

    notice = ""
    if mode == "development":
        notice = DEV_NOTICE
    elif counts["modules_with_content"] == 0:
        notice = EMPTY_NOTICE

    atlas_view = {
        "name_zh": atlas_config["atlas"]["name_zh"],
        "name_en": atlas_config["atlas"]["name_en"],
        "description": atlas_config["atlas"]["description"],
        "version": atlas_config["versions"]["atlas_version"],
        "mode": mode,
        "build_date": build_date_text,
        "build_id": build_id,
    }

    html = assemble.render_page(atlas_view, counts, tracks, nav_html, search_entries, notice)

    html_path = output_path_for(repo, mode, output_override)
    html_path.parent.mkdir(parents=True, exist_ok=True)
    payload = html.encode("utf-8")
    html_path.write_bytes(payload)

    digest = release.sha256_bytes(payload)
    manifest_path = html_path.parent / "manifest.json"
    manifest = release.build_manifest(
        atlas=atlas_view,
        versions=atlas_config["versions"],
        release_type=atlas_config["release"]["release_type"],
        taxonomy_version=resolve_taxonomy_version(repo),
        mode=mode,
        build_date=build_date_text,
        build_id=build_id,
        artifact_path=html_path,
        artifact_bytes=payload,
        counts=counts,
        content_stats=published_content_stats(repo, nodes),
        provenance=release.git_provenance(repo),
        search_entries=len(search_entries),
        included_ids=sorted(selection.included_ids),
        excluded_ids=sorted(selection.excluded_ids),
        source_counts=source_report.counts(),
        notes=[notice] if notice else [],
    )
    release.validate_manifest(manifest, repo)
    release.write_manifest(manifest_path, manifest)
    release.write_checksum(html_path, digest)

    expectation = ArtifactExpectation(
        mode=mode,
        atlas_version=atlas_config["versions"]["atlas_version"],
        included_ids=selection.included_ids,
        excluded_ids=selection.excluded_ids,
        excluded_titles=[item.title for item in selection.excluded],
        search_entry_count=len(search_entries),
        track_count=counts["tracks"],
        track_codes=[track["code"] for track in tracks],
        modules_with_content=counts["modules_with_content"],
        registry_ids={node["canonical_id"] for node in nodes},
        excluded_title_nodes={item.title: item.node["canonical_id"] for item in selection.excluded},
        title_collision_allowlist=title_collisions,
    )
    artifact_report = Report()
    artifact_validator.validate(repo, html_path, manifest_path, expectation, artifact_report)

    return BuildResult(
        mode=mode,
        ok=not artifact_report.blocking,
        html_path=html_path,
        manifest_path=manifest_path,
        digest=digest,
        counts=counts,
        search_entries=len(search_entries),
        included_ids=sorted(selection.included_ids),
        excluded_ids=sorted(selection.excluded_ids),
        source_report=source_report,
        artifact_report=artifact_report,
        expectation=expectation,
    )


def _print_report(title: str, report: Report) -> None:
    counts = report.counts()
    print(f"{title}: ERROR {counts['ERROR']}, CRITICAL {counts['CRITICAL']}, WARNING {counts['WARNING']}, INFO {counts['INFO']}")
    for issue in report.sorted_issues():
        if issue.level in ("ERROR", "CRITICAL", "WARNING"):
            print("  " + issue.render())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the standalone Atlas HTML artifact.")
    parser.add_argument("--mode", choices=MODES, default="development", help="build mode (default: development)")
    parser.add_argument("--repo", default=str(REPO_ROOT), help="repository root")
    parser.add_argument("--build-date", help="fixed UTC timestamp for reproducible builds, e.g. 2026-12-15T00:00:00Z")
    parser.add_argument("--out", help="override the output HTML path")
    parser.add_argument("--json", metavar="PATH", help="write the build summary as JSON")
    args = parser.parse_args(argv)

    repo = pathlib.Path(args.repo).resolve()
    when = resolve_build_date(args.build_date) if args.build_date else None

    try:
        result = build(repo, args.mode, build_date=when, output_override=args.out)
    except BuildAborted as exc:
        print(f"BUILD FAILED: {exc}")
        _print_report("Source validation", exc.report)
        return 1
    except Exception as exc:  # noqa: BLE001 - report unexpected failures clearly
        print(f"BUILD FAILED: {type(exc).__name__}: {exc}")
        return 2

    print(f"AI Engineering Knowledge Atlas — build (mode: {result.mode})")
    print(f"artifact: {result.html_path}")
    print(f"manifest: {result.manifest_path}")
    print(f"sha256:   {result.digest}")
    print(
        f"coverage: {result.counts['tracks']} tracks, "
        f"{result.counts['modules_with_content']}/{result.counts['modules_total']} modules with content, "
        f"{result.search_entries} search entries"
    )
    _print_report("Source V1-V5", result.source_report)
    _print_report("Artifact V6", result.artifact_report)
    print(f"Result: {'PASSED' if result.ok else 'FAILED'}")

    if args.json:
        target = pathlib.Path(args.json)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            json.dumps(result.summary(), ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"Summary written: {target}")

    return 0 if result.ok else 1


if __name__ == "__main__":
    sys.exit(main())