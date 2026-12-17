"""Repository finalization regression tests (Steps 3.6.4 and 3.6.7).

These tests protect the long-term repository contract:
  * canonical Standalone HTML is tracked, hash-consistent and reproducible;
  * dist/ tracks only the whitelisted reading artifact files;
  * repository docs, CI workflow and license files stay present and consistent;
  * the Apache-2.0 grant remains bounded by the exact file map;
  * repository hygiene (paths, emails, secrets, size, artifact policy) stays clean.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
CANONICAL_HTML = "dist/AI-Engineering-Knowledge-Atlas.html"
CANONICAL_SHA = "dist/AI-Engineering-Knowledge-Atlas.html.sha256"
CANONICAL_MANIFEST = "dist/manifest.json"
EXPECTED_SHA256 = "b9d62c0664992b65823c527e936f8e021ea56c9f45356c9ba0f8beaab9630334"
EXPECTED_APACHE_TEXT_SHA256 = (
    "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
)

ALLOWED_DIST = {
    "dist/.gitkeep",
    CANONICAL_HTML,
    CANONICAL_SHA,
    CANONICAL_MANIFEST,
}

REQUIRED_DOCS = [
    "README.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SECURITY.md",
    "docs/architecture-overview.md",
    "docs/repository-guide.md",
    "docs/taxonomy-and-canonical-id.md",
    "docs/content-lifecycle-and-review.md",
    "docs/setup-and-build.md",
    "docs/html-artifact-policy.md",
    "docs/maintenance-and-contribution.md",
    "docs/license-decision.md",
]


def _git(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args],
        cwd=str(REPO_ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


def _sha256(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def test_canonical_html_exists_and_matches_hash() -> None:
    html = REPO_ROOT / CANONICAL_HTML
    assert html.is_file()
    actual = _sha256(html)
    assert actual == EXPECTED_SHA256
    sha_record = (REPO_ROOT / CANONICAL_SHA).read_text(encoding="utf-8").strip().split()
    assert sha_record == [EXPECTED_SHA256, "AI-Engineering-Knowledge-Atlas.html"]
    manifest = json.loads((REPO_ROOT / CANONICAL_MANIFEST).read_text(encoding="utf-8"))
    assert manifest["artifact"]["sha256"] == EXPECTED_SHA256
    assert manifest["artifact"]["bytes"] == html.stat().st_size


def test_canonical_html_structure() -> None:
    html = (REPO_ROOT / CANONICAL_HTML).read_text(encoding="utf-8")
    articles = re.findall(r"<article\b", html)
    assert len(articles) == 121
    assert html.count('data-content-status="Published"') >= 121
    assert "id=\"atlas-search-index\"" in html
    assert html.count('<figure class="mermaid-diagram"') == 41
    assert 'class="language-mermaid"' not in html
    assert not re.findall(r'<(?:script|link)[^>]+(?:src|href)=["\']https?://', html, flags=re.I)
    manifest = json.loads((REPO_ROOT / CANONICAL_MANIFEST).read_text(encoding="utf-8"))
    assert manifest["coverage"]["search_entries"] == 128
    assert manifest["content"]["published_modules"] == 118
    assert manifest["content"]["published_topics"] == 3
    assert manifest["content"]["unpublished_modules"] == 0
    assert manifest["release"]["mode"] == "production"
    assert manifest["validation"]["artifact_v6"] == "passed"


def test_gitignore_whitelists_only_canonical_dist_files() -> None:
    text = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
    for line in [
        "dist/*",
        "!dist/.gitkeep",
        "!dist/AI-Engineering-Knowledge-Atlas.html",
        "!dist/AI-Engineering-Knowledge-Atlas.html.sha256",
        "!dist/manifest.json",
    ]:
        assert line in text.splitlines()

    not_ignored = _git(["check-ignore", "-q", CANONICAL_HTML])
    assert not_ignored.returncode == 1, "canonical HTML must NOT be ignored"
    ignored = _git(["check-ignore", "-q", "dist/dev/AI-Engineering-Knowledge-Atlas.dev.html"])
    assert ignored.returncode == 0, "dev build output must remain ignored"
    ignored_validation = _git(["check-ignore", "-q", "dist/validation/AI-Engineering-Knowledge-Atlas.validation.html"])
    assert ignored_validation.returncode == 0
    ignored_history = _git(["check-ignore", "-q", "dist/step-3.6.3-production/AI-Engineering-Knowledge-Atlas.html"])
    assert ignored_history.returncode == 0


def test_gitattributes_protects_canonical_html_bytes() -> None:
    text = (REPO_ROOT / ".gitattributes").read_text(encoding="utf-8")
    assert "dist/AI-Engineering-Knowledge-Atlas.html -text -diff" in text.splitlines()


def test_tracked_dist_files_are_whitelisted() -> None:
    proc = _git(["ls-files", "-z", "dist"])
    tracked = [p for p in proc.stdout.decode("utf-8").split("\0") if p]
    assert set(tracked) == ALLOWED_DIST, tracked
    for required in [CANONICAL_HTML, CANONICAL_SHA, CANONICAL_MANIFEST]:
        assert required in tracked


def test_required_docs_exist() -> None:
    for rel in REQUIRED_DOCS:
        p = REPO_ROOT / rel
        assert p.is_file(), f"missing doc: {rel}"
        assert p.stat().st_size > 500, f"doc unexpectedly small: {rel}"


def test_markdown_relative_links_resolve() -> None:
    for rel in REQUIRED_DOCS:
        p = REPO_ROOT / rel
        text = p.read_text(encoding="utf-8")
        for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (p.parent / path_part).resolve()
            assert resolved.exists(), f"{rel}: broken relative link {target}"


def test_ci_workflow_present_and_covers_gates() -> None:
    ci = (REPO_ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    assert "pytest" in ci
    assert "--mode development" in ci
    assert "--mode validation" in ci
    assert "--mode production" in ci
    assert "check_repo_hygiene.py" in ci
    assert "--build-date 2026-12-17T00:00:00Z" in ci
    assert "sha256sum" in ci
    assert "python-version" in ci
    assert "check_verification_ledger.py" in ci


def test_verification_protocol_is_documented_and_referenced() -> None:
    protocol_path = REPO_ROOT / "governance" / "repository-change-verification-protocol.md"
    assert protocol_path.is_file()
    protocol = protocol_path.read_text(encoding="utf-8")
    for required in (
        "L1",
        "L2",
        "L3",
        "Valid",
        "Failed",
        "Stale",
        "Not Run",
        "Blocked",
        "reports/verification/verification-ledger.yaml",
        "reports/verification/change-records/",
    ):
        assert required in protocol, f"protocol missing required content: {required}"

    agents = (REPO_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "repository-change-verification-protocol.md" in agents
    for path in (
        REPO_ROOT / "CONTRIBUTING.md",
        REPO_ROOT / "docs" / "maintenance-and-contribution.md",
        REPO_ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md",
    ):
        text = path.read_text(encoding="utf-8")
        assert "repository-change-verification-protocol.md" in text, (
            f"{path.relative_to(REPO_ROOT)} does not reference the verification protocol"
        )

    assert (REPO_ROOT / "reports" / "verification" / "change-records" / "README.md").is_file()


def test_verification_ledger_validator_rejects_invalid_entries() -> None:
    script_path = REPO_ROOT / "build" / "scripts" / "check_verification_ledger.py"
    spec = importlib.util.spec_from_file_location("check_verification_ledger", script_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    valid_entry = {
        "id": "pytest",
        "level": "L2",
        "title": "full pytest",
        "command": "python -m pytest build/tests -q",
        "scope": ["**"],
        "baseline": "b1",
        "status": "Valid",
        "result": "passed",
        "verified_at": "2026-12-17T22:00:00+08:00",
    }
    ledger = {
        "schema_version": 1,
        "protocol": "governance/repository-change-verification-protocol.md",
        "updated_at": "2026-12-17T22:00:00+08:00",
        "baselines": {
            "b1": {
                "commit": "a" * 40,
                "branch": "main",
                "worktree": "clean",
                "recorded_at": "2026-12-17T22:00:00+08:00",
            }
        },
        "entries": [valid_entry],
    }
    assert module.validate_ledger(ledger, REPO_ROOT) == []
    assert module.stale_entries(ledger, "a" * 40) == []
    assert module.stale_entries(ledger, "b" * 40) == ["pytest"]

    broken = dict(ledger)
    broken["entries"] = [
        {**valid_entry, "status": "Valid", "result": None, "verified_at": None},
        {**valid_entry, "id": "full-test-suite", "status": "Done"},
    ]
    errors = module.validate_ledger(broken, REPO_ROOT)
    joined = "\n".join(errors)
    assert "not a standard check id" in joined
    assert "status must be one of" in joined
    assert "requires result" in joined and "requires verified_at" in joined

    dirty_baseline = dict(ledger)
    dirty_baseline["baselines"] = {
        "b1": {**ledger["baselines"]["b1"], "worktree": "dirty"}
    }
    errors = module.validate_ledger(dirty_baseline, REPO_ROOT)
    assert any("dirty_tracked_files" in error for error in errors)
    assert module.stale_entries(dirty_baseline, "a" * 40) == ["pytest"]


def test_verification_ledger_passes_check() -> None:
    script = REPO_ROOT / "build" / "scripts" / "check_verification_ledger.py"
    proc = subprocess.run(
        [sys.executable, str(script)],
        cwd=str(REPO_ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    out = proc.stdout.decode("utf-8", errors="replace")
    assert proc.returncode == 0, out


def test_license_files_and_exact_code_scope() -> None:
    license_file = REPO_ROOT / "LICENSE"
    apache_text = REPO_ROOT / "LICENSES" / "Apache-2.0.txt"
    code_map_file = REPO_ROOT / "CODE-LICENSE-MAP.md"
    content_rights = REPO_ROOT / "CONTENT-RIGHTS.md"
    third_party = REPO_ROOT / "THIRD-PARTY-NOTICES.md"

    for path in (license_file, apache_text, code_map_file, content_rights, third_party):
        assert path.is_file(), f"missing licensing file: {path.relative_to(REPO_ROOT)}"
        assert path.stat().st_size > 500

    assert not (REPO_ROOT / "LICENSE.md").exists()
    license_text = license_file.read_text(encoding="utf-8")
    assert "Copyright (c) 2026 AI Engineering Knowledge Atlas. All rights reserved." in license_text
    assert "Split Licensing" in license_text
    assert "Apache License" in license_text
    assert "does **not** apply to the repository as a whole" in license_text
    assert "CODE-LICENSE-MAP.md" in license_text
    assert "CONTENT-RIGHTS.md" in license_text
    assert "THIRD-PARTY-NOTICES.md" in license_text

    assert _sha256(apache_text) == EXPECTED_APACHE_TEXT_SHA256
    apache_body = apache_text.read_text(encoding="utf-8")
    assert "Apache License" in apache_body and "Version 2.0, January 2004" in apache_body

    code_map = code_map_file.read_text(encoding="utf-8")
    assert "Only the files explicitly listed below are" in code_map
    assert "No bulk or directory grants" in code_map

    listed = re.findall(
        r"^(build/[A-Za-z0-9_./-]+\.(?:py|css|js|j2)|\.github/workflows/ci\.yml)$",
        code_map,
        flags=re.M,
    )
    assert len(listed) == 36, listed
    assert len(set(listed)) == 36, "duplicate entries in CODE-LICENSE-MAP.md"
    for rel in listed:
        assert (REPO_ROOT / rel).is_file(), f"CODE-LICENSE-MAP lists missing file: {rel}"
    assert "build/scripts/check_repo_hygiene.py" in listed
    assert "build/scripts/check_verification_ledger.py" in listed
    assert "build/scripts/mermaid.py" in listed
    assert "build/tests/test_repository_finalization.py" in listed
    assert ".github/workflows/ci.yml" in listed

    excluded_prefixes = (
        "tracks/",
        "topics/",
        "registry/",
        "governance/",
        "reports/",
        "docs/",
        "dist/",
        "schemas/",
        "config/",
        "templates/",
        "releases/",
        "resources/",
        "indexes/",
    )
    for rel in listed:
        assert not rel.startswith(excluded_prefixes), f"non-code path in Apache map: {rel}"

    content_text = content_rights.read_text(encoding="utf-8")
    assert "All Rights Reserved" in content_text
    assert "CODE-LICENSE-MAP.md" in content_text

    third_party_text = third_party.read_text(encoding="utf-8")
    assert "Third-Party" in third_party_text
    assert "requirements.txt" in third_party_text
    assert "CODE-LICENSE-MAP.md" in third_party_text


def test_public_repository_documents_and_readme_license_links() -> None:
    readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    for target in (
        "LICENSE",
        "CONTENT-RIGHTS.md",
        "CODE-LICENSE-MAP.md",
        "THIRD-PARTY-NOTICES.md",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "CODE_OF_CONDUCT.md",
        "CHANGELOG.md",
    ):
        assert (REPO_ROOT / target).is_file(), f"missing root repository document: {target}"
        assert f"]({target})" in readme or f"]({target}#" in readme, (
            f"README does not link to {target}"
        )

    for required in (
        "118",
        "3",
        "7 个 Track",
        "Standalone HTML",
        "Apache",
        "All Rights Reserved",
        "validate.py",
        "build.py",
        "pytest",
        "check_repo_hygiene.py",
        "requirements.txt",
    ):
        assert required in readme, f"README missing required content: {required}"

    assert (REPO_ROOT / ".github" / "ISSUE_TEMPLATE" / "bug_report.yml").is_file()
    assert (REPO_ROOT / ".github" / "ISSUE_TEMPLATE" / "content_issue.yml").is_file()
    assert (REPO_ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").is_file()
    contributing = (REPO_ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
    assert "CODE-LICENSE-MAP.md" in contributing and "Apache" in contributing
    assert "Pull Request" in contributing and "All Rights Reserved" in contributing
    conduct = (REPO_ROOT / "CODE_OF_CONDUCT.md").read_text(encoding="utf-8")
    assert "期望行为" in conduct and "不可接受的行为" in conduct and "报告" in conduct
    security = (REPO_ROOT / "SECURITY.md").read_text(encoding="utf-8")
    assert "Security" in security and "Report a vulnerability" in security
    for rel in ("CONTRIBUTING.md", "CODE_OF_CONDUCT.md", "SECURITY.md"):
        assert len((REPO_ROOT / rel).read_text(encoding="utf-8").strip()) > 500


def test_current_docs_do_not_claim_license_is_undecided() -> None:
    current_docs = [REPO_ROOT / "README.md", *sorted((REPO_ROOT / "docs").glob("*.md"))]
    stale_patterns = (
        "尚未决定",
        "尚未创建 LICENSE",
        "未创建 `LICENSE`",
        "没有 `LICENSE` 文件",
        "License 未决",
        "建议保持",
        "保持 GitHub 仓库为 Private",
    )
    for path in current_docs:
        text = path.read_text(encoding="utf-8")
        for pattern in stale_patterns:
            assert pattern not in text, f"{path.name} still contains stale license statement: {pattern}"

    decision = (REPO_ROOT / "docs" / "license-decision.md").read_text(encoding="utf-8")
    assert "Step 3.6.6" in decision
    assert "Apache" in decision
    assert "All Rights Reserved" in decision
    assert "CODE-LICENSE-MAP.md" in decision
    assert "LICENSE" in decision


def test_privacy_hygiene_rules_detect_sensitive_shapes() -> None:
    script_path = REPO_ROOT / "build" / "scripts" / "check_repo_hygiene.py"
    spec = importlib.util.spec_from_file_location("check_repo_hygiene", script_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    samples = {
        "windows-absolute-path": "path " + "D:" + "/" + "work/atlas",
        "windows-user-directory-path": "path " + "C:" + "\\" + "Users" + "\\" + "Example" + "\\" + "AppData",
        "posix-user-home-path": "path " + "/" + "Users/" + "example/docs",
        "personal-email-address": "contact " + "owner" + "@" + "outlook.com",
        "remote-url-credentials": (
            "https://" + "user" + ":" + "secret" + "@" + "github.com/org/repo.git"
        ),
        "private-remote-url": "http://" + "192.168.1.10" + "/repo.git",
        "github-token-shaped-string": "token " + "gh" + "p_" + "A" * 30,
        "private-key-block": "-----BEGIN " + "PRIVATE KEY-----",
    }
    for expected_rule, text in samples.items():
        rules = {finding["rule"] for finding in module.scan_text(text, "sample.txt")}
        assert expected_rule in rules, f"{expected_rule} not detected for sample: {rules}"

    # Public URLs, SSH GitHub remotes and placeholder paths must not be false positives.
    for text in (
        "https://arxiv.org/abs/1706.03762",
        "git remote uses git@github.com:org/repo.git",
        "path <repo-root>/build/scripts/check_repo_hygiene.py",
        "docs link https://github.com/org/repo/blob/main/README.md",
    ):
        assert module.scan_text(text, "clean.md") == [], module.scan_text(text, "clean.md")


def test_repository_hygiene_passes() -> None:
    script = REPO_ROOT / "build" / "scripts" / "check_repo_hygiene.py"
    proc = subprocess.run(
        [sys.executable, str(script)],
        cwd=str(REPO_ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    out = proc.stdout.decode("utf-8", errors="replace")
    assert proc.returncode == 0, out
    assert "Repository hygiene: PASS" in out