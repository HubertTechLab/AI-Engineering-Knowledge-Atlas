#!/usr/bin/env python3
"""Repository hygiene checks for the AI Engineering Knowledge Atlas.

Examines Git-tracked files (or optionally untracked, non-ignored files) for:
  * personal absolute paths (Windows drive paths with either slash style,
    Windows user directories, POSIX user home paths);
  * personal email addresses and remote URLs containing credentials or private hosts;
  * common credential / secret patterns;
  * canonical Standalone HTML presence, tracking policy and hash consistency;
  * disallowed tracked files under dist/ or large unexpected binaries.

Stdlib only. Intended for local validation and GitHub Actions CI.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

ALLOWED_DIST_FILES = {
    "dist/.gitkeep",
    "dist/AI-Engineering-Knowledge-Atlas.html",
    "dist/AI-Engineering-Knowledge-Atlas.html.sha256",
    "dist/manifest.json",
}
REQUIRED_DIST_FILES = {
    "dist/AI-Engineering-Knowledge-Atlas.html",
    "dist/AI-Engineering-Knowledge-Atlas.html.sha256",
    "dist/manifest.json",
}

TEXT_SUFFIXES = {
    ".md", ".markdown", ".txt", ".rst",
    ".yaml", ".yml",
    ".json", ".jsonl",
    ".py", ".sh", ".ps1", ".bat", ".cmd",
    ".toml", ".ini", ".cfg", ".conf",
    ".html", ".htm", ".css", ".js", ".j2", ".jinja", ".jinja2",
    ".xml", ".csv", ".sql", ".ts", ".tsx", ".jsx",
}
TEXT_FILENAMES = {
    ".gitignore", ".gitattributes", ".gitkeep", "LICENSE", "LICENSE.md",
    "NOTICE", "README", "Makefile", "Dockerfile",
}
# The canonical HTML is a hash-verified, generated artifact and is validated separately.
# Its inputs are ordinary text files and are scanned; the generated copy is skipped here.
SCAN_SKIP_PATHS = {
    "dist/AI-Engineering-Knowledge-Atlas.html",
    "build/scripts/check_repo_hygiene.py",
}
MAX_SCAN_BYTES = 1_000_000
MAX_TRACKED_FILE_BYTES = 1_500_000

# Build sensitive patterns from fragments so this file does not trip its own scanner.
# The drive-letter rule deliberately rejects URL schemes such as https:// (the
# colon must be preceded by a standalone drive letter, not by a scheme character).
EMAIL_ALLOWLIST = {
    "git@github.com",
    "noreply@github.com",
}
EMAIL_ALLOWLIST_SUFFIXES = (
    "@users.noreply.github.com",
)

_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    (
        "windows-absolute-path",
        re.compile(r"(?<![A-Za-z0-9+.-])[A-Za-z]:[\\/][^\s`\"'<>)]+"),
    ),
    (
        "windows-user-directory-path",
        re.compile(r"(?i)(?<![A-Za-z0-9+.-])[A-Za-z]:[\\/]Users[\\/][^\\/\s`\"'<>]+"),
    ),
    (
        "posix-user-home-path",
        re.compile(r"/(?:Users|home)/[A-Za-z0-9._-]+/"),
    ),
    (
        "personal-email-address",
        re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    ),
    (
        "remote-url-credentials",
        re.compile(r"(?i)\bhttps?://[^\s/@:]+(?::[^\s/@]*)?@[^\s/]+"),
    ),
    (
        "private-remote-url",
        re.compile(
            r"(?i)\b(?:https?|ssh|git)://(?:[^\s/@]+@)?"
            r"(?:localhost|127\.0\.0\.1|10\.\d{1,3}\.\d{1,3}\.\d{1,3}"
            r"|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})"
            r"(?::\d+)?(?:/|\b)"
        ),
    ),
    (
        "github-token-shaped-string",
        re.compile("(?:gh" + r"p_[A-Za-z0-9]{20,}|github" + r"_pat_[A-Za-z0-9_]{20,})"),
    ),
    (
        "api-key-shaped-string",
        re.compile(r"(?<![A-Za-z0-9])" + "sk" + r"-[A-Za-z0-9_-]{20,}"),
    ),
    (
        "aws-access-key-id",
        re.compile(r"(?<![A-Z0-9])AK" + r"IA[0-9A-Z]{16}(?![A-Z0-9])"),
    ),
    (
        "private-key-block",
        re.compile("-----BEGIN " + r"(?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----"),
    ),
    (
        "literal-secret-assignment",
        re.compile(
            r"(?i)\b(?:password|passwd|api[_-]?secret|client[_-]?secret|access[_-]?token)\b"
            r"\s*[:=]\s*[\"'][^\"'\s]{6,}[\"']"
        ),
    ),
]

RULE_GUIDANCE = {
    "windows-absolute-path": "remove personal absolute paths; use repository-relative paths or placeholders",
    "windows-user-directory-path": "remove the local user directory; use repository-relative paths or placeholders",
    "posix-user-home-path": "remove personal absolute paths; use repository-relative paths or placeholders",
    "personal-email-address": "remove personal email addresses; use the hosting platform contact channel or a placeholder",
    "remote-url-credentials": "remove embedded remote credentials and rotate the credential if real",
    "private-remote-url": "remove private-network or localhost remotes; document placeholder hosts only",
    "github-token-shaped-string": "remove the credential and rotate it; never commit tokens",
    "api-key-shaped-string": "remove the credential and rotate it; never commit API keys",
    "aws-access-key-id": "remove the credential and rotate it",
    "private-key-block": "remove the private key and rotate it",
    "literal-secret-assignment": "remove the literal secret; use placeholders or environment variables",
}


def _git(repo: Path, args: List[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args],
        cwd=str(repo),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


def list_files(repo: Path, include_untracked: bool = False) -> List[str]:
    git_args = ["ls-files", "-z"]
    if include_untracked:
        git_args = ["ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    proc = _git(repo, git_args)
    if proc.returncode != 0:
        raise RuntimeError(
            "git ls-files failed: " + proc.stderr.decode("utf-8", errors="replace").strip()
        )
    raw = proc.stdout.decode("utf-8", errors="replace")
    return [item for item in raw.split("\0") if item]


def _is_text_candidate(rel_path: str) -> bool:
    if rel_path in SCAN_SKIP_PATHS:
        return False
    p = Path(rel_path)
    if p.name in TEXT_FILENAMES or p.name.startswith(".git"):
        return True
    return p.suffix.lower() in TEXT_SUFFIXES


def _looks_binary(data: bytes) -> bool:
    return b"\x00" in data[:8192]


def _email_is_allowlisted(value: str) -> bool:
    lowered = value.lower()
    if lowered in EMAIL_ALLOWLIST:
        return True
    return any(lowered.endswith(suffix) for suffix in EMAIL_ALLOWLIST_SUFFIXES)


def scan_text(text: str, rel_path: str) -> List[Dict[str, object]]:
    findings: List[Dict[str, object]] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for rule, pattern in _PATTERNS:
            if rule == "personal-email-address":
                emails = pattern.findall(line)
                if not any(not _email_is_allowlisted(email) for email in emails):
                    continue
            elif not pattern.search(line):
                continue
            findings.append(
                {
                    "file": rel_path,
                    "line": line_no,
                    "rule": rule,
                }
            )
    return findings


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def check_dist_policy(
    repo: Path,
    tracked: Iterable[str],
    include_untracked: bool = False,
) -> Dict[str, object]:
    tracked_set = set(tracked)
    issues: List[str] = []
    notes: List[str] = []

    dist_files = sorted(p for p in tracked_set if p.startswith("dist/"))
    if include_untracked:
        # For local pre-commit runs, show untracked-but-not-ignored dist files as warnings.
        for p in dist_files:
            if p not in ALLOWED_DIST_FILES:
                issues.append(f"disallowed tracked file under dist/: {p}")
    else:
        for p in dist_files:
            if p not in ALLOWED_DIST_FILES:
                issues.append(f"disallowed tracked file under dist/: {p}")

    for required in sorted(REQUIRED_DIST_FILES):
        if required not in tracked_set:
            issues.append(f"canonical artifact file is not tracked: {required}")

    html_path = repo / "dist" / "AI-Engineering-Knowledge-Atlas.html"
    sha_path = repo / "dist" / "AI-Engineering-Knowledge-Atlas.html.sha256"
    manifest_path = repo / "dist" / "manifest.json"

    html_sha: Optional[str] = None
    html_bytes: Optional[int] = None
    if html_path.is_file():
        html_sha = _sha256_file(html_path)
        html_bytes = html_path.stat().st_size
        notes.append(f"canonical html sha256={html_sha} bytes={html_bytes}")
    else:
        issues.append("canonical HTML file is missing on disk: dist/AI-Engineering-Knowledge-Atlas.html")

    if sha_path.is_file():
        first = sha_path.read_text(encoding="utf-8").strip().split()
        recorded = first[0].lower() if first else ""
        recorded_name = first[1] if len(first) > 1 else ""
        if recorded_name and recorded_name != "AI-Engineering-Knowledge-Atlas.html":
            issues.append(
                "sha256 file refers to unexpected filename: " + recorded_name
            )
        if html_sha and recorded != html_sha:
            issues.append(
                f"canonical html sha256 mismatch: file says {recorded}, computed {html_sha}"
            )
    else:
        issues.append("canonical sha256 file is missing on disk")

    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            issues.append(f"manifest.json is not valid JSON: {exc}")
            manifest = None
        if isinstance(manifest, dict):
            art = manifest.get("artifact", {})
            if html_sha and art.get("sha256") != html_sha:
                issues.append(
                    "manifest artifact.sha256 mismatch: file says "
                    f"{art.get('sha256')}, computed {html_sha}"
                )
            if html_bytes is not None and art.get("bytes") != html_bytes:
                issues.append(
                    f"manifest artifact.bytes mismatch: file says {art.get('bytes')}, actual {html_bytes}"
                )
            coverage = manifest.get("coverage", {})
            content = manifest.get("content", {})
            if coverage.get("search_entries") != 128:
                issues.append(
                    f"manifest coverage.search_entries expected 128, got {coverage.get('search_entries')}"
                )
            if content.get("published_documents") != 121:
                issues.append(
                    f"manifest content.published_documents expected 121, got {content.get('published_documents')}"
                )
            if content.get("unpublished_modules") != 0:
                issues.append(
                    f"manifest content.unpublished_modules expected 0, got {content.get('unpublished_modules')}"
                )
            if manifest.get("release", {}).get("mode") != "production":
                issues.append("manifest release.mode is not production")
            if manifest.get("validation", {}).get("artifact_v6") != "passed":
                issues.append("manifest validation.artifact_v6 is not passed")
    else:
        issues.append("manifest.json is missing on disk")

    return {
        "issues": issues,
        "notes": notes,
        "tracked_dist_files": dist_files,
        "html_sha256": html_sha,
        "html_bytes": html_bytes,
    }


LARGE_FILE_EXEMPT = {
    # The canonical Standalone HTML is intentionally a single self-contained file
    # (~2.9 MB) and is integrity-checked by hash instead of size.
    "dist/AI-Engineering-Knowledge-Atlas.html",
}


def check_large_files(repo: Path, tracked: Iterable[str]) -> List[str]:
    issues: List[str] = []
    for rel_path in tracked:
        if rel_path in LARGE_FILE_EXEMPT:
            continue
        p = repo / rel_path
        if not p.is_file():
            continue
        size = p.stat().st_size
        if size > MAX_TRACKED_FILE_BYTES:
            issues.append(f"tracked file exceeds size limit ({size} bytes): {rel_path}")
    return issues


def run_hygiene(repo: Path, include_untracked: bool = False) -> Dict[str, object]:
    files = list_files(repo, include_untracked=include_untracked)
    findings: List[Dict[str, object]] = []
    scanned = 0
    skipped = 0

    for rel_path in files:
        if rel_path in SCAN_SKIP_PATHS:
            skipped += 1
            continue
        if not _is_text_candidate(rel_path):
            skipped += 1
            continue
        p = repo / rel_path
        if not p.is_file():
            continue
        size = p.stat().st_size
        if size > MAX_SCAN_BYTES:
            skipped += 1
            continue
        try:
            data = p.read_bytes()
        except OSError as exc:
            findings.append({"file": rel_path, "line": 0, "rule": f"unreadable-file: {exc}"})
            continue
        if _looks_binary(data):
            skipped += 1
            continue
        text = data.decode("utf-8", errors="replace")
        scanned += 1
        findings.extend(scan_text(text, rel_path))

    dist_report = check_dist_policy(repo, files, include_untracked=include_untracked)
    large_issues = check_large_files(repo, files)

    issues: List[str] = []
    for f in findings:
        rule = str(f["rule"])
        guidance = RULE_GUIDANCE.get(rule, "review and remove the sensitive content")
        issues.append(f"{f['file']}:{f['line']}: {rule} ({guidance})")
    issues.extend(dist_report["issues"])  # type: ignore[arg-type]
    issues.extend(large_issues)

    findings_by_rule: Dict[str, int] = {}
    for finding in findings:
        rule = str(finding["rule"])
        findings_by_rule[rule] = findings_by_rule.get(rule, 0) + 1

    return {
        "files_considered": len(files),
        "files_scanned": scanned,
        "files_skipped": skipped,
        "findings": findings,
        "findings_by_rule": findings_by_rule,
        "large_file_issues": large_issues,
        "dist": dist_report,
        "issues": issues,
        "passed": len(issues) == 0,
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check repository hygiene, tracked artifact policy and canonical HTML hashes."
    )
    parser.add_argument(
        "--repo",
        default=".",
        help="Repository root (default: current directory).",
    )
    parser.add_argument(
        "--include-untracked",
        action="store_true",
        help="Also scan untracked, non-ignored files (useful before committing).",
    )
    parser.add_argument("--json", dest="json_out", help="Write machine-readable JSON report to this path.")
    args = parser.parse_args(argv)

    repo = Path(args.repo).resolve()
    if not (repo / ".git").exists():
        print("ERROR: not a git repository: " + str(args.repo), file=sys.stderr)
        return 2

    report = run_hygiene(repo, include_untracked=args.include_untracked)

    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )

    status = "PASS" if report["passed"] else "FAIL"
    print(f"Repository hygiene: {status}")
    print(
        "files considered={files_considered} scanned={files_scanned} skipped={files_skipped}".format(
            **report
        )
    )
    by_rule = report.get("findings_by_rule", {})
    if by_rule:
        print("privacy findings by rule: " + ", ".join(f"{k}={v}" for k, v in sorted(by_rule.items())))
    dist = report["dist"]  # type: ignore[assignment]
    for note in dist["notes"]:  # type: ignore[index]
        print("  " + str(note))
    if report["issues"]:
        print("Issues:")
        for issue in report["issues"]:  # type: ignore[union-attr]
            print("  - " + str(issue))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())