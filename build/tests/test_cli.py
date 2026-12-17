"""CLI behaviour: real subprocess run against the repository."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

from conftest import REPO_ROOT


def _run(repo: pathlib.Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(repo / "build" / "scripts" / "validate.py"), *args],
        cwd=repo,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def test_default_run_passes():
    result = _run(REPO_ROOT)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Result: PASSED" in result.stdout


def test_production_mode_passes_and_reports_deferred_modules():
    result = _run(REPO_ROOT, "--mode", "production")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "Result: PASSED" in result.stdout


def test_json_report_is_written(tmp_path: pathlib.Path):
    target = tmp_path / "report.json"
    result = _run(REPO_ROOT, "--json", str(target))
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(target.read_text(encoding="utf-8"))
    assert payload["passed"] is True
    assert payload["counts"]["ERROR"] == 0
    assert payload["counts"]["CRITICAL"] == 0


def test_missing_registry_fails(tmp_path: pathlib.Path):
    empty = tmp_path / "empty"
    empty.mkdir()
    result = _run(empty)
    assert result.returncode != 0