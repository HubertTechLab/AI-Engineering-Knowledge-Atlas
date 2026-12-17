"""Validation CLI for the AI Engineering Knowledge Atlas.

Usage:
    python build/scripts/validate.py --mode validation

Modes:
    validation   check the whole repository, no publishing semantics
    development  check, and report what a local preview would include
    production   check, and verify release prerequisites

Exit code 0 means no blocking issue (ERROR or CRITICAL). Warnings and info do
not block, but must still be reviewed before a release.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

BUILD_DIR = pathlib.Path(__file__).resolve().parents[1]
REPO_ROOT = BUILD_DIR.parent
sys.path.insert(0, str(BUILD_DIR))

from validators import (  # noqa: E402
    collision_validator,
    content_validator,
    file_validator,
    reference_validator,
    schema_validator,
    taxonomy_validator,
)
from validators.common import Report, load_config, load_registry  # noqa: E402

MODES = ("validation", "development", "production")


def run(repo: pathlib.Path, mode: str) -> Report:
    report = Report()
    cfg = load_config(repo)

    nodes = load_registry(repo, cfg["registry_files"]["nodes"])
    resources = load_registry(repo, cfg["registry_files"]["resources"])
    relationships = load_registry(repo, cfg["registry_files"]["relationships"])
    links = load_registry(repo, cfg["registry_files"]["resource_links"])
    taxonomy = load_registry(repo, cfg["registry_files"]["taxonomy"])
    events = load_registry(repo, cfg["registry_files"]["taxonomy_events"])

    documents = file_validator.validate(repo, cfg, nodes, report)
    schema_validator.validate(repo, cfg, report)
    taxonomy_validator.validate(repo, cfg, nodes, taxonomy, report)
    reference_validator.validate(
        repo, cfg, nodes, resources, relationships, links, events, documents, report
    )
    collision_validator.validate(repo, cfg, nodes, documents, report)
    content_validator.validate(repo, cfg, nodes, documents, mode, report)

    if mode == "production":
        missing = [
            node["canonical_id"]
            for node in nodes
            if node["node_type"] == "Module" and node["canonical_id"] not in documents
        ]
        if missing:
            preview = ", ".join(missing[:5]) + (" ..." if len(missing) > 5 else "")
            report.info(
                "V6-release",
                f"{len(missing)} modules have no document yet and will be omitted from the release ({preview})",
            )
        status = taxonomy[0].get("status") if taxonomy else None
        if status != "Active":
            report.error("V6-release", "production build requires an Active taxonomy metadata record")

    return report


def build_payload(report: Report, repo: pathlib.Path, mode: str) -> dict[str, object]:
    return {
        "tool": "validate.py",
        "mode": mode,
        "repo": str(repo),
        "counts": report.counts(),
        "blocking": len(report.blocking),
        "passed": not report.blocking,
        "issues": [issue.as_dict() for issue in report.sorted_issues()],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate the AI Engineering Knowledge Atlas repository.")
    parser.add_argument("--mode", choices=MODES, default="validation", help="validation scope")
    parser.add_argument("--repo", default=str(REPO_ROOT), help="repository root (defaults to this repo)")
    parser.add_argument("--json", metavar="PATH", help="also write a machine-readable report to PATH")
    parser.add_argument("--quiet", action="store_true", help="only print the summary line")
    args = parser.parse_args(argv)

    repo = pathlib.Path(args.repo).resolve()
    try:
        report = run(repo, args.mode)
    except Exception as exc:  # noqa: BLE001 - surface loader failures as a validation failure
        print(f"FATAL loader failure: {type(exc).__name__}: {exc}")
        return 2

    counts = report.counts()

    if not args.quiet:
        print(f"AI Engineering Knowledge Atlas — validation (mode: {args.mode})")
        print(f"repo: {repo}")
        print("")
        for issue in report.sorted_issues():
            print(issue.render())
        print("")

    summary = ", ".join(f"{level}: {counts[level]}" for level in ("ERROR", "CRITICAL", "WARNING", "INFO"))
    print(f"Summary: {summary}")
    print(f"Result: {'PASSED' if not report.blocking else 'FAILED'}")

    if args.json:
        target = pathlib.Path(args.json)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            json.dumps(build_payload(report, repo, args.mode), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"Report written: {target}")

    return 0 if not report.blocking else 1


if __name__ == "__main__":
    sys.exit(main())