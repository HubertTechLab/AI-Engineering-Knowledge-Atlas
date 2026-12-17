"""Release archive (D-25), packaging (D-23) and gate (D-21) regressions.

The archive must be append-only and byte-verifiable, the package must never be
overwritten, and the gate must reject tampered evidence. These tests exercise the
real scripts through their CLIs, not private helpers.
"""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
import pathlib
import shutil
import sys

import pytest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
BUILD_DIR = REPO_ROOT / "build"
SCRIPTS_DIR = BUILD_DIR / "scripts"
for entry in (str(BUILD_DIR), str(SCRIPTS_DIR)):
    if entry not in sys.path:
        sys.path.insert(0, entry)

BUILD_DATE = "2026-12-15T13:59:00Z"


def _load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


build_cli = _load("atlas_build_cli_archive", "build.py")
archive_cli = _load("atlas_release_archive", "release_archive.py")
package_cli = _load("atlas_package", "package.py")
gate_cli = _load("atlas_release_gate", "release_gate.py")


@pytest.fixture(scope="module")
def prod_build(tmp_path_factory: pytest.TempPathFactory):
    output = tmp_path_factory.mktemp("atlas-archive-build") / "atlas.html"
    return build_cli.build(
        REPO_ROOT,
        "production",
        build_date=dt.datetime.fromisoformat(BUILD_DATE.replace("Z", "+00:00")),
        output_override=str(output),
    )


@pytest.fixture()
def staging(tmp_path: pathlib.Path, prod_build) -> dict:
    notes = tmp_path / "release-notes.md"
    notes.write_text(
        "# vtest\n\n已发布 Module 7 / 118，未发布 111。\n\nSHA-256: abc\n\n## 已知限制\n\n- none\n",
        encoding="utf-8",
    )
    start = tmp_path / "start-here.txt"
    start.write_text(
        "解压后双击 HTML。打开后可用搜索。覆盖范围：10 篇。离线可用。反馈见主题。\n" * 8,
        encoding="utf-8",
    )
    repo = tmp_path / "repo"
    (repo / "releases").mkdir(parents=True)
    return {
        "repo": repo,
        "artifact": prod_build.html_path,
        "manifest": prod_build.manifest_path,
        "notes": notes,
        "start": start,
    }


def _create(staging, version: str = "v9.9.9-test", status: str = "candidate") -> int:
    return archive_cli.main(
        [
            "create",
            "--repo",
            str(staging["repo"]),
            "--version",
            version,
            "--artifact",
            str(staging["artifact"]),
            "--manifest",
            str(staging["manifest"]),
            "--notes",
            str(staging["notes"]),
            "--start-here",
            str(staging["start"]),
            "--status",
            status,
            "--identity",
            "test entry",
        ]
    )


def test_archive_create_and_verify(staging) -> None:
    assert _create(staging) == 0
    entry = staging["repo"] / "releases" / "v9.9.9-test"
    assert (entry / "build-record.json").is_file()
    index = json.loads((staging["repo"] / "releases" / "index.json").read_text(encoding="utf-8"))
    assert index["entries"][0]["status"] == "candidate"
    assert index["entries"][0]["identity"] == "test entry"
    assert archive_cli.main(["verify", "--repo", str(staging["repo"])]) == 0


def test_archive_refuses_to_overwrite(staging) -> None:
    _create(staging)
    with pytest.raises(SystemExit):
        _create(staging)


def test_archive_verify_detects_tampering(staging) -> None:
    _create(staging)
    entry = staging["repo"] / "releases" / "v9.9.9-test"
    tampered = entry / "AI-Engineering-Knowledge-Atlas.html"
    tampered.write_bytes(tampered.read_bytes() + b"\n<!-- tampered -->\n")
    assert archive_cli.main(["verify", "--repo", str(staging["repo"])]) == 1


def test_backup_and_restore_round_trip(staging, tmp_path: pathlib.Path) -> None:
    _create(staging)
    backup = tmp_path / "backup"
    assert archive_cli.main(["backup", "--repo", str(staging["repo"]), "--target", str(backup)]) == 0
    assert (backup / "index.json").is_file()
    restored = tmp_path / "restored"
    assert (
        archive_cli.main(
            [
                "restore",
                "--backup",
                str(backup),
                "--version",
                "v9.9.9-test",
                "--to",
                str(restored),
            ]
        )
        == 0
    )
    original = staging["repo"] / "releases" / "v9.9.9-test" / "AI-Engineering-Knowledge-Atlas.html"
    restored_file = restored / "v9.9.9-test" / "AI-Engineering-Knowledge-Atlas.html"
    assert archive_cli.sha256_file(original) == archive_cli.sha256_file(restored_file)
    with pytest.raises(SystemExit):
        archive_cli.main(
            ["restore", "--backup", str(backup), "--version", "v9.9.9-test", "--to", str(restored)]
        )


def test_package_builds_zip_with_sidecar(staging, tmp_path: pathlib.Path) -> None:
    _create(staging)
    output = tmp_path / "pkg.zip"
    assert (
        package_cli.main(
            [
                "--repo",
                str(staging["repo"]),
                "--release-dir",
                "releases/v9.9.9-test",
                "--out",
                str(output),
            ]
        )
        == 0
    )
    assert output.is_file()
    sidecar = output.with_suffix(".zip.sha256")
    assert archive_cli.sha256_file(output) in sidecar.read_text(encoding="utf-8")
    import zipfile

    with zipfile.ZipFile(output) as archive:
        assert sorted(archive.namelist()) == sorted(
            [
                "AI-Engineering-Knowledge-Atlas.html",
                "manifest.json",
                "开始使用.txt",
                "release-notes.md",
                "SHA256SUMS.txt",
            ]
        )


def test_package_refuses_to_overwrite(staging, tmp_path: pathlib.Path) -> None:
    _create(staging)
    output = tmp_path / "pkg.zip"
    output.write_bytes(b"existing")
    with pytest.raises(SystemExit):
        package_cli.main(
            [
                "--repo",
                str(staging["repo"]),
                "--release-dir",
                "releases/v9.9.9-test",
                "--out",
                str(output),
            ]
        )
    assert output.read_bytes() == b"existing"


def test_package_rejects_manifest_mismatch(staging, tmp_path: pathlib.Path) -> None:
    _create(staging)
    entry = staging["repo"] / "releases" / "v9.9.9-test"
    html = entry / "AI-Engineering-Knowledge-Atlas.html"
    html.write_bytes(html.read_bytes() + b"\n<!-- drift -->\n")
    with pytest.raises(SystemExit):
        package_cli.main(
            [
                "--repo",
                str(staging["repo"]),
                "--release-dir",
                "releases/v9.9.9-test",
                "--out",
                str(tmp_path / "pkg.zip"),
            ]
        )


def test_gate_content_disclosure_matches_repository(prod_build) -> None:
    manifest = json.loads(prod_build.manifest_path.read_text(encoding="utf-8"))
    gate_cli.RESULTS.clear()
    gate_cli.check_content_disclosure(REPO_ROOT, manifest)
    assert gate_cli.RESULTS[0]["status"] == "PASS", gate_cli.RESULTS


def test_browser_evidence_is_explicit_about_untested_platforms() -> None:
    evidence = json.loads((REPO_ROOT / "reports" / "browser-verification.json").read_text(encoding="utf-8"))
    platforms = {item["platform"]: item for item in evidence["platforms"]}
    assert platforms["Chrome Desktop"]["status"] == "verified"
    for name, item in platforms.items():
        assert item["status"] in {"verified", "not_evaluated", "failed"}
        if item["status"] == "not_evaluated":
            assert item["limitations"], f"{name} claims nothing was tested but gives no reason"
    assert evidence["artifact"]["sha256"] == "b9d62c0664992b65823c527e936f8e021ea56c9f45356c9ba0f8beaab9630334"