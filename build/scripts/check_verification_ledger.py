#!/usr/bin/env python3
"""Validate the Repository Change Verification Protocol ledger.

Checks `reports/verification/verification-ledger.yaml` against the contract in
`governance/repository-change-verification-protocol.md`:

  * required top-level fields, baseline records and entry fields;
  * `id` must be one of the standard check ids defined by the protocol;
  * `status`, `level` and `worktree` must use the protocol enumerations;
  * `Valid` / `Failed` entries must carry a result, a timestamp and an existing
    baseline; optional `report` paths must exist inside the repository;
  * with `--require-current-head`, every `Valid` entry must be bound to the
    current HEAD, otherwise it is reported as stale (local L2 use only; CI does
    not use this flag because CI runs on a different checkout).

Stdlib + PyYAML only. Intended for local L1/L2 verification and GitHub Actions CI.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

SCHEMA_VERSION = 1
STATUSES = {"Valid", "Failed", "Stale", "Not Run", "Blocked"}
WORKTREE_STATES = {"clean", "dirty"}
COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
TIMESTAMP_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?(\.\d+)?(Z|[+-]\d{2}:?\d{2})$")

# Standard check ids from the protocol (section 6) and the levels they belong to.
STANDARD_CHECKS: Dict[str, set] = {
    "diff-review": {"L1"},
    "hygiene": {"L1", "L2"},
    "ledger": {"L1", "L2"},
    "validate-development": {"L2"},
    "validate-validation": {"L2"},
    "validate-production": {"L2"},
    "pytest": {"L2"},
    "build-reproducibility": {"L2"},
    "docs-links": {"L2"},
    "license-scope": {"L2"},
    "clean-clone-build": {"L3"},
    "ci": {"L3"},
    "history-privacy": {"L3"},
    "license-boundary": {"L3"},
    "standalone-offline": {"L3"},
    "release-gate": {"L3"},
}

REQUIRED_TOP_LEVEL = ("schema_version", "protocol", "updated_at", "baselines", "entries")
REQUIRED_BASELINE_FIELDS = ("commit", "branch", "worktree", "recorded_at")
REQUIRED_ENTRY_FIELDS = ("id", "level", "title", "command", "scope", "baseline", "status")


def _head(repo: Path) -> Optional[str]:
    proc = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=str(repo),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if proc.returncode != 0:
        return None
    return proc.stdout.decode("utf-8", errors="replace").strip()


def _check_timestamp(value: object, label: str, errors: List[str]) -> None:
    if not isinstance(value, str) or not TIMESTAMP_RE.match(value):
        errors.append(f"{label}: expected an ISO 8601 timestamp, got {value!r}")
        return
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        errors.append(f"{label}: timestamp cannot be parsed: {value!r}")


def validate_ledger(ledger: Dict[str, object], repo: Path) -> List[str]:
    errors: List[str] = []
    if not isinstance(ledger, dict):
        return ["ledger root must be a mapping"]

    for key in REQUIRED_TOP_LEVEL:
        if key not in ledger:
            errors.append(f"missing top-level field: {key}")
    if errors:
        return errors

    if ledger["schema_version"] != SCHEMA_VERSION:
        errors.append(f"schema_version must be {SCHEMA_VERSION}, got {ledger['schema_version']!r}")

    protocol = ledger["protocol"]
    if not isinstance(protocol, str) or not (repo / protocol).is_file():
        errors.append(f"protocol path does not exist in repository: {protocol!r}")
    _check_timestamp(ledger["updated_at"], "updated_at", errors)

    baselines = ledger["baselines"]
    if not isinstance(baselines, dict) or not baselines:
        errors.append("baselines must be a non-empty mapping")
        baselines = {}
    for name, baseline in baselines.items():
        label = f"baselines.{name}"
        if not isinstance(baseline, dict):
            errors.append(f"{label}: must be a mapping")
            continue
        for field in REQUIRED_BASELINE_FIELDS:
            if field not in baseline:
                errors.append(f"{label}: missing field {field}")
        if "commit" in baseline and (
            not isinstance(baseline["commit"], str) or not COMMIT_RE.match(baseline["commit"])
        ):
            errors.append(f"{label}: commit must be a 40-character lowercase SHA, got {baseline['commit']!r}")
        if baseline.get("worktree") not in WORKTREE_STATES:
            errors.append(f"{label}: worktree must be one of {sorted(WORKTREE_STATES)}, got {baseline.get('worktree')!r}")
        if baseline.get("worktree") == "dirty":
            count = baseline.get("dirty_tracked_files")
            if not isinstance(count, int) or count < 0:
                errors.append(f"{label}: dirty baseline requires a non-negative integer dirty_tracked_files")
        if "recorded_at" in baseline:
            _check_timestamp(baseline["recorded_at"], f"{label}.recorded_at", errors)

    entries = ledger["entries"]
    if not isinstance(entries, list) or not entries:
        errors.append("entries must be a non-empty list")
        entries = []
    seen: Dict[str, int] = {}
    for index, entry in enumerate(entries):
        label = f"entries[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{label}: must be a mapping")
            continue
        for field in REQUIRED_ENTRY_FIELDS:
            if field not in entry:
                errors.append(f"{label}: missing field {field}")
        if "id" in entry:
            check_id = entry["id"]
            label = f"entries[{check_id}]"
            if check_id in seen:
                errors.append(f"{label}: duplicate id (first at entries[{seen[check_id]}])")
            seen.setdefault(check_id, index)
            if check_id not in STANDARD_CHECKS:
                errors.append(f"{label}: not a standard check id defined by the protocol")
        if "level" in entry:
            level = entry["level"]
            if level not in {"L1", "L2", "L3"}:
                errors.append(f"{label}: level must be L1, L2 or L3, got {level!r}")
            elif "id" in entry and entry["id"] in STANDARD_CHECKS and level not in STANDARD_CHECKS[entry["id"]]:
                errors.append(f"{label}: check id is not defined at level {level}")
        if "scope" in entry and (
            not isinstance(entry["scope"], list)
            or not entry["scope"]
            or not all(isinstance(item, str) and item for item in entry["scope"])
        ):
            errors.append(f"{label}: scope must be a non-empty list of path globs")
        if "baseline" in entry and entry["baseline"] not in baselines:
            errors.append(f"{label}: unknown baseline {entry['baseline']!r}")
        if "status" in entry and entry["status"] not in STATUSES:
            errors.append(f"{label}: status must be one of {sorted(STATUSES)}, got {entry['status']!r}")
        if entry.get("status") in {"Valid", "Failed"}:
            for field in ("result", "verified_at"):
                if not entry.get(field):
                    errors.append(f"{label}: status {entry['status']} requires {field}")
            if entry.get("verified_at"):
                _check_timestamp(entry["verified_at"], f"{label}.verified_at", errors)
        if "report" in entry and entry["report"] is not None:
            report = entry["report"]
            if not isinstance(report, str) or Path(report).is_absolute():
                errors.append(f"{label}: report must be a repository-relative path")
            elif not (repo / report).exists():
                errors.append(f"{label}: report path does not exist: {report}")
    return errors


def stale_entries(ledger: Dict[str, object], head: Optional[str]) -> List[str]:
    """Return ids of Valid entries whose baseline commit is not the current HEAD."""
    if head is None:
        return ["<unable to resolve HEAD>"]
    baselines = ledger.get("baselines", {}) if isinstance(ledger, dict) else {}
    stale: List[str] = []
    for entry in ledger.get("entries", []) if isinstance(ledger, dict) else []:
        if not isinstance(entry, dict) or entry.get("status") != "Valid":
            continue
        baseline = baselines.get(entry.get("baseline"), {})
        if not isinstance(baseline, dict) or baseline.get("commit") != head or baseline.get("worktree") != "clean":
            stale.append(str(entry.get("id")))
    return stale


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate the verification ledger structure and status validity."
    )
    parser.add_argument("--repo", default=".", help="Repository root (default: current directory).")
    parser.add_argument(
        "--ledger",
        default="reports/verification/verification-ledger.yaml",
        help="Ledger path relative to the repository root.",
    )
    parser.add_argument(
        "--require-current-head",
        action="store_true",
        help="Fail when any Valid entry is bound to a commit or worktree state other than the current clean HEAD.",
    )
    parser.add_argument("--json", dest="json_out", help="Write machine-readable JSON report to this path.")
    args = parser.parse_args(argv)

    try:
        import yaml
    except ImportError:  # pragma: no cover - dependency is pinned in requirements.txt
        print("ERROR: PyYAML is required (see requirements.txt).", file=sys.stderr)
        return 2

    repo = Path(args.repo).resolve()
    ledger_path = repo / args.ledger
    if not ledger_path.is_file():
        print("ERROR: ledger not found: " + args.ledger, file=sys.stderr)
        return 2

    try:
        with ledger_path.open(encoding="utf-8") as handle:
            ledger = yaml.safe_load(handle)
    except yaml.YAMLError as exc:
        print(f"Verification ledger: FAIL\n  - invalid YAML: {exc}")
        return 1

    errors = validate_ledger(ledger, repo)
    stale: List[str] = []
    if args.require_current_head and not errors:
        stale = stale_entries(ledger, _head(repo))
        for check_id in stale:
            errors.append(f"entries[{check_id}]: status Valid but baseline is not the current clean HEAD (mark Stale or re-run)")

    report = {
        "ledger": args.ledger,
        "entries": len(ledger.get("entries", [])) if isinstance(ledger, dict) else 0,
        "errors": errors,
        "stale": stale,
        "passed": not errors,
    }
    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    status = "PASS" if report["passed"] else "FAIL"
    print(f"Verification ledger: {status}")
    print(f"entries={report['entries']} baselines={len(ledger.get('baselines', {})) if isinstance(ledger, dict) else 0}")
    if stale:
        print("stale at current HEAD: " + ", ".join(stale))
    if errors:
        print("Issues:")
        for issue in errors:
            print("  - " + issue)
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
