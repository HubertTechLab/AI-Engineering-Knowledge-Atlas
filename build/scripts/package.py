"""Distribution packaging (D-23): unencrypted ZIP + SHA-256 records.

The archive is a thin, reproducible wrapper around an already-archived release
entry. It never overwrites an existing package, never encrypts anything
(D-24 keeps encryption deferred) and refuses to package an entry whose hashes
do not verify.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import sys
import tempfile
import zipfile

BUILD_DIR = pathlib.Path(__file__).resolve().parents[1]
REPO_ROOT = BUILD_DIR.parent

DISTRIBUTION_FILES = (
    "AI-Engineering-Knowledge-Atlas.html",
    "manifest.json",
    "开始使用.txt",
    "release-notes.md",
    "SHA256SUMS.txt",
)


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def package(release_dir: pathlib.Path, output: pathlib.Path) -> dict:
    if not release_dir.is_dir():
        raise SystemExit(f"release directory not found: {release_dir}")
    missing = [name for name in DISTRIBUTION_FILES if not (release_dir / name).is_file()]
    if missing:
        raise SystemExit(f"release directory is incomplete: missing {', '.join(missing)}")
    if output.exists():
        raise SystemExit(f"refusing to overwrite an existing package: {output}")

    manifest = json.loads((release_dir / "manifest.json").read_text(encoding="utf-8"))
    html = release_dir / "AI-Engineering-Knowledge-Atlas.html"
    html_hash = sha256_file(html)
    if html_hash != manifest["artifact"]["sha256"]:
        raise SystemExit("HTML hash does not match the manifest; refusing to package")

    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name in DISTRIBUTION_FILES:
            archive.write(release_dir / name, arcname=name)

    # Verify by re-reading the archive: names must survive and bytes must match.
    problems: list[str] = []
    with zipfile.ZipFile(output) as archive:
        names = archive.namelist()
        if sorted(names) != sorted(DISTRIBUTION_FILES):
            problems.append(f"unexpected archive contents: {names}")
        with tempfile.TemporaryDirectory() as tmp:
            archive.extractall(tmp)
            for name in DISTRIBUTION_FILES:
                extracted = pathlib.Path(tmp) / name
                if not extracted.is_file():
                    problems.append(f"extraction lost {name}")
                    continue
                if sha256_file(extracted) != sha256_file(release_dir / name):
                    problems.append(f"extracted bytes differ for {name}")
    if problems:
        output.unlink(missing_ok=True)
        raise SystemExit("packaging verification failed: " + "; ".join(problems))

    zip_hash = sha256_file(output)
    sidecar = output.with_suffix(output.suffix + ".sha256")
    sidecar.write_text(f"{zip_hash}  {output.name}\n", encoding="utf-8")

    return {
        "package": str(output),
        "filename": output.name,
        "bytes": output.stat().st_size,
        "sha256": zip_hash,
        "html_sha256": html_hash,
        "html_bytes": html.stat().st_size,
        "compression": "zip-deflate-level-9",
        "encrypted": False,
        "contents": list(DISTRIBUTION_FILES),
        "sidecar": str(sidecar),
        "atlas_version": manifest["release"]["atlas_version"],
        "release_type": manifest["release"]["release_type"],
        "build_id": manifest["release"]["build_id"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Package an archived release as an unencrypted ZIP.")
    parser.add_argument("--repo", default=str(REPO_ROOT))
    parser.add_argument("--release-dir", required=True, help="e.g. releases/v0.1.0-20261215")
    parser.add_argument("--out", required=True, help="target .zip path (must not exist)")
    parser.add_argument("--json", help="write a packaging summary as JSON")
    args = parser.parse_args(argv)

    repo = pathlib.Path(args.repo).resolve()
    release_dir = pathlib.Path(args.release_dir)
    if not release_dir.is_absolute():
        release_dir = repo / release_dir
    output = pathlib.Path(args.out)
    if not output.is_absolute():
        output = repo / output

    result = package(release_dir, output)
    print(f"package:  {result['package']}")
    print(f"bytes:    {result['bytes']} (html {result['html_bytes']})")
    print(f"sha256:   {result['sha256']}")
    print(f"html:     {result['html_sha256']}")
    print(f"encrypted: {result['encrypted']}  compression: {result['compression']}")
    if args.json:
        target = pathlib.Path(args.json)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"summary:  {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())