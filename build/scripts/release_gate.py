"""Release Eligibility Gate (D-21).

Runs the approved gates against an archived release entry and prints a table with
PASS / WARN / FAIL plus the evidence each verdict rests on. A FAIL always exits
non-zero; WARN items are limitations that must be disclosed in the Release Notes.

Usage:
    python build/scripts/release_gate.py --version v0.1.0-20261215
    python build/scripts/release_gate.py --version v0.1.0-20261215 --json dist/reports/release-gate.json
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import subprocess
import sys
import tempfile

BUILD_DIR = pathlib.Path(__file__).resolve().parents[1]
REPO_ROOT = BUILD_DIR.parent
SCRIPTS_DIR = BUILD_DIR / "scripts"
for entry in (str(BUILD_DIR), str(SCRIPTS_DIR)):
    if entry not in sys.path:
        sys.path.insert(0, entry)

import release_archive  # noqa: E402
from validators.content_validator import split_frontmatter  # noqa: E402

PYTHON = sys.executable
RESULTS: list[dict] = []


def record(gate: str, status: str, evidence: str) -> None:
    RESULTS.append({"gate": gate, "status": status, "evidence": evidence})


def check_validation(repo: pathlib.Path) -> None:
    problems: list[str] = []
    details: list[str] = []
    for mode in ("development", "validation", "production"):
        proc = subprocess.run(
            [PYTHON, str(SCRIPTS_DIR / "validate.py"), "--mode", mode],
            cwd=str(repo),
            capture_output=True,
            text=True,
        )
        tail = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else "(no output)"
        details.append(f"{mode}: {tail}")
        if "Result: PASSED" not in proc.stdout:
            problems.append(f"{mode} did not pass")
    if problems:
        record("V1-V6 three modes", "FAIL", "; ".join(problems))
    else:
        record("V1-V6 three modes", "PASS", " | ".join(details))


def check_tests(repo: pathlib.Path) -> None:
    skip_hits = []
    for path in (repo / "build" / "tests").glob("*.py"):
        text = path.read_text(encoding="utf-8")
        for number, line in enumerate(text.splitlines(), start=1):
            if re.search(r"pytest\.mark\.(skip|skipif|xfail)|pytest\.xfail", line):
                skip_hits.append(f"{path.name}:{number}")
    proc = subprocess.run(
        [PYTHON, "-m", "pytest", "build/tests", "-q"],
        cwd=str(repo),
        capture_output=True,
        text=True,
    )
    tail = proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else "(no output)"
    failed = proc.returncode != 0 or "failed" in tail or "error" in tail.lower()
    if failed:
        record("Full test suite", "FAIL", tail)
        return
    if skip_hits:
        record("Full test suite", "FAIL", f"{tail}; unexplained skip/xfail markers: {', '.join(skip_hits)}")
        return
    record("Full test suite", "PASS", f"{tail}; no skip/xfail markers in build/tests")


def check_determinism(repo: pathlib.Path, entry_dir: pathlib.Path, manifest: dict) -> str:
    build_date = manifest["release"]["build_date"]
    with tempfile.TemporaryDirectory() as tmp:
        output = pathlib.Path(tmp) / "atlas.html"
        proc = subprocess.run(
            [
                PYTHON,
                str(SCRIPTS_DIR / "build.py"),
                "--mode",
                manifest["release"]["mode"],
                "--build-date",
                build_date,
                "--out",
                str(output),
            ],
            cwd=str(repo),
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0 or not output.is_file():
            record("Deterministic rebuild", "FAIL", f"rebuild failed: {proc.stdout.strip()[-300:]}")
            return "failed"
        rebuilt = release_archive.sha256_file(output)
    archived = release_archive.sha256_file(entry_dir / "AI-Engineering-Knowledge-Atlas.html")
    if rebuilt != archived:
        record(
            "Deterministic rebuild",
            "FAIL",
            f"rebuild {rebuilt} != archived {archived} (build_date {build_date})",
        )
        return "failed"
    record("Deterministic rebuild", "PASS", f"same sha256 {rebuilt} at build_date {build_date}")
    return "passed"


def check_manifest(repo: pathlib.Path, entry_dir: pathlib.Path, manifest: dict) -> None:
    problems = []
    html = entry_dir / "AI-Engineering-Knowledge-Atlas.html"
    artifact = manifest["artifact"]
    if artifact["sha256"] != release_archive.sha256_file(html):
        problems.append("manifest sha256 != archived html")
    if artifact["bytes"] != html.stat().st_size:
        problems.append("manifest bytes != archived html size")
    if artifact["filename"] != "AI-Engineering-Knowledge-Atlas.html":
        problems.append("manifest filename mismatch")
    if manifest["validation"]["source_v1_v5"] != "passed":
        problems.append("source validation not recorded as passed")
    if problems:
        record("Manifest / artifact consistency", "FAIL", "; ".join(problems))
    else:
        record(
            "Manifest / artifact consistency",
            "PASS",
            f"{artifact['bytes']} B, sha256 {artifact['sha256'][:12]}…, manifest v{manifest['manifest_version']}",
        )


def check_content_disclosure(repo: pathlib.Path, manifest: dict) -> None:
    published_modules = published_topics = 0
    versions: dict[str, int] = {}
    for path in list(repo.glob("tracks/**/modules/KA-N-*.md")) + list(repo.glob("topics/**/KA-N-*.md")):
        frontmatter, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        if not frontmatter or frontmatter.get("content_status") != "Published":
            continue
        if "topics" in path.parts:
            published_topics += 1
        else:
            published_modules += 1
        version = str(frontmatter.get("content_version"))
        versions[version] = versions.get(version, 0) + 1
    content = manifest["content"]
    problems = []
    if content["published_modules"] != published_modules:
        problems.append(f"published_modules {content['published_modules']} != {published_modules}")
    if content["published_topics"] != published_topics:
        problems.append(f"published_topics {content['published_topics']} != {published_topics}")
    if content["published_documents"] != published_modules + published_topics:
        problems.append("published_documents != modules + topics")
    if content["unpublished_modules"] != manifest["coverage"]["modules_total"] - published_modules:
        problems.append("unpublished_modules does not reconcile with modules_total")
    if content["content_versions"] != versions:
        problems.append("content_versions does not match the documents on disk")
    if problems:
        record("Content disclosure", "FAIL", "; ".join(problems))
    else:
        record(
            "Content disclosure",
            "PASS",
            f"{content['published_documents']} published ({published_modules} Module + {published_topics} Topic), "
            f"{content['unpublished_modules']} unpublished modules",
        )


def check_archive(repo: pathlib.Path, entry_dir: pathlib.Path, version: str) -> None:
    problems = release_archive.verify_entry(entry_dir)
    index = release_archive.load_index(repo)
    entries = {item["version"]: item for item in index["entries"]}
    if version not in entries:
        problems.append("version missing from releases/index.json")
    else:
        recorded = entries[version]["artifact_sha256"]
        actual = release_archive.sha256_file(entry_dir / "AI-Engineering-Knowledge-Atlas.html")
        if recorded != actual:
            problems.append("index hash disagrees with archived artifact")
        if entries[version]["status"] not in release_archive.ENTRY_STATUSES:
            problems.append("index status is not an approved value")
    if problems:
        record("Release archive", "FAIL", "; ".join(problems))
    else:
        record("Release archive", "PASS", f"{version} verified; status={entries[version]['status']}")


def check_versions(repo: pathlib.Path, manifest: dict) -> None:
    import yaml

    config = yaml.safe_load((repo / "config" / "atlas.yaml").read_text(encoding="utf-8"))
    taxonomy = yaml.safe_load((repo / "registry" / "taxonomy.yaml").read_text(encoding="utf-8"))
    release = manifest["release"]
    problems = [
        f"{key} mismatch" for key, value in config["versions"].items() if release.get(key) != value
    ]
    if release["taxonomy_version"] != taxonomy["items"][0]["taxonomy_version"]:
        problems.append("taxonomy_version mismatch")
    if "schema_version" in release:
        problems.append("ambiguous schema_version still present")
    if problems:
        record("Version semantics", "FAIL", "; ".join(problems))
    else:
        record(
            "Version semantics",
            "PASS",
            f"atlas {release['atlas_version']} / registry {release['registry_version']} / "
            f"taxonomy {release['taxonomy_version']} / node spec {release['node_specification_version']}",
        )


def check_user_docs(entry_dir: pathlib.Path, manifest: dict) -> None:
    problems = []
    notes = entry_dir / "release-notes.md"
    start = entry_dir / "开始使用.txt"
    manifest_path = entry_dir / "manifest.json"
    for path, minimum in ((notes, 400), (start, 400), (manifest_path, 200)):
        if not path.is_file():
            problems.append(f"{path.name} missing")
        elif path.stat().st_size < minimum:
            problems.append(f"{path.name} is suspiciously small")
    if start.is_file():
        text = start.read_text(encoding="utf-8")
        for needle in ("解压", "打开", "搜索", "覆盖范围", "离线", "反馈"):
            if needle not in text:
                problems.append(f"{path.name} does not cover '{needle}'")
    if notes.is_file():
        text = notes.read_text(encoding="utf-8")
        for needle in ("已发布 Module", "未发布", "SHA-256", "已知限制"):
            if needle not in text:
                problems.append(f"release-notes.md does not cover '{needle}'")
    if problems:
        record("User documentation", "FAIL", "; ".join(problems[:6]))
    else:
        record("User documentation", "PASS", "release-notes.md + 开始使用.txt cover the required sections")


def check_browser(repo: pathlib.Path, evidence_path: pathlib.Path) -> None:
    if not evidence_path.is_file():
        record("Browser compatibility", "FAIL", f"missing evidence: {evidence_path}")
        return
    data = json.loads(evidence_path.read_text(encoding="utf-8"))
    platforms = {item["platform"]: item for item in data.get("platforms", [])}
    problems = []
    verified = [name for name, item in platforms.items() if item["status"] == "verified"]
    if not any(name.startswith("Chrome") for name in verified):
        problems.append("Chrome is not marked verified")
    if not any(name.startswith("Edge") for name in verified):
        problems.append("Edge is not marked verified")
    for name, item in platforms.items():
        if item["status"] not in ("verified", "not_evaluated", "failed"):
            problems.append(f"{name}: unknown status {item['status']}")
        if item["status"] == "not_evaluated" and not item.get("limitations"):
            problems.append(f"{name}: not_evaluated without an explanation")
    unevaluated = [name for name, item in platforms.items() if item["status"] == "not_evaluated"]
    if problems:
        record("Browser compatibility", "FAIL", "; ".join(problems))
    elif unevaluated:
        record(
            "Browser compatibility",
            "WARN",
            f"verified: {', '.join(verified)}; not evaluated: {', '.join(unevaluated)} (disclosed in release notes)",
        )
    else:
        record("Browser compatibility", "PASS", f"verified: {', '.join(verified)}")


def check_package(package_path: pathlib.Path | None) -> None:
    if package_path is None:
        record("Distribution package", "WARN", "no package path supplied; ZIP not checked")
        return
    if not package_path.is_file():
        record("Distribution package", "FAIL", f"package missing: {package_path}")
        return
    sidecar = package_path.with_suffix(package_path.suffix + ".sha256")
    if not sidecar.is_file():
        record("Distribution package", "FAIL", "package sha256 sidecar missing")
        return
    declared = sidecar.read_text(encoding="utf-8").split()[0]
    actual = release_archive.sha256_file(package_path)
    if declared != actual:
        record("Distribution package", "FAIL", "package sha256 sidecar does not match")
        return
    import zipfile

    with zipfile.ZipFile(package_path) as archive:
        names = sorted(archive.namelist())
    expected = sorted(
        [
            "AI-Engineering-Knowledge-Atlas.html",
            "manifest.json",
            "开始使用.txt",
            "release-notes.md",
            "SHA256SUMS.txt",
        ]
    )
    if names != expected:
        record("Distribution package", "FAIL", f"unexpected contents: {names}")
        return
    record(
        "Distribution package",
        "PASS",
        f"{package_path.name}: {package_path.stat().st_size} B, sha256 {actual[:12]}…, unencrypted",
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the Release Eligibility Gate (D-21).")
    parser.add_argument("--repo", default=str(REPO_ROOT))
    parser.add_argument("--version", required=True, help="archived version directory name, e.g. v0.1.0-20261215")
    parser.add_argument("--browser-evidence", default="reports/browser-verification.json")
    parser.add_argument("--package", help="distribution .zip to check (optional)")
    parser.add_argument("--json", help="write the gate report as JSON")
    args = parser.parse_args(argv)

    repo = pathlib.Path(args.repo).resolve()
    entry_dir = repo / "releases" / args.version
    if not entry_dir.is_dir():
        print(f"FAIL archive entry not found: {entry_dir}")
        return 2
    manifest = json.loads((entry_dir / "manifest.json").read_text(encoding="utf-8"))
    browser_evidence = pathlib.Path(args.browser_evidence)
    if not browser_evidence.is_absolute():
        browser_evidence = repo / browser_evidence
    package_path = pathlib.Path(args.package) if args.package else None
    if package_path is not None and not package_path.is_absolute():
        package_path = repo / package_path

    check_validation(repo)
    check_tests(repo)
    determinism = check_determinism(repo, entry_dir, manifest)
    check_manifest(repo, entry_dir, manifest)
    check_content_disclosure(repo, manifest)
    check_archive(repo, entry_dir, args.version)
    check_versions(repo, manifest)
    check_user_docs(entry_dir, manifest)
    check_browser(repo, browser_evidence)
    check_package(package_path)

    print(f"Release Eligibility Gate — {args.version} ({manifest['release']['atlas_version']}, {manifest['release']['release_type']})")
    print(f"generated: {dt.datetime.now(tz=dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
    print("")
    width = max(len(item["gate"]) for item in RESULTS)
    for item in RESULTS:
        print(f"{item['status']:4}  {item['gate']:<{width}}  {item['evidence']}")

    fails = [item for item in RESULTS if item["status"] == "FAIL"]
    warns = [item for item in RESULTS if item["status"] == "WARN"]
    verdict = "FAIL" if fails else ("PASS WITH LIMITATIONS" if warns else "PASS")
    print("")
    print(f"verdict: {verdict}  (pass {len(RESULTS) - len(fails) - len(warns)}, warn {len(warns)}, fail {len(fails)})")

    if args.json:
        target = pathlib.Path(args.json)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            json.dumps(
                {
                    "gate_version": "1.0",
                    "version": args.version,
                    "atlas_version": manifest["release"]["atlas_version"],
                    "release_type": manifest["release"]["release_type"],
                    "determinism": determinism,
                    "verdict": verdict,
                    "results": RESULTS,
                },
                ensure_ascii=False,
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )
        print(f"report: {target}")

    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())