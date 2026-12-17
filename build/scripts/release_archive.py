"""Append-only release archive (D-25).

Commands
--------
create   archive one build as an immutable release entry
verify   re-check every archived entry against its recorded hashes
backup   mirror ``releases/`` to an independent location and record hashes
restore  restore one entry from a backup and verify it byte for byte

Rules enforced here (D-25):
* an existing ``releases/<version>`` directory is never overwritten;
* ``releases/index.json`` only grows;
* every entry carries an explicit ``status`` and ``identity`` so a build can
  never be mistaken for a published release;
* restored files must match the recorded SHA-256 or the command fails.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import pathlib
import shutil
import sys

ARCHIVE_ROOT_NAME = "releases"
INDEX_NAME = "index.json"
INDEX_VERSION = "1.0"
ENTRY_STATUSES = ("candidate", "released", "superseded", "withdrawn")

# Distribution-facing files that belong to an archived entry (D-23 / D-26).
ENTRY_FILES = (
    "AI-Engineering-Knowledge-Atlas.html",
    "manifest.json",
    "release-notes.md",
    "开始使用.txt",
    "build-record.json",
    "SHA256SUMS.txt",
)

# SHA256SUMS.txt cannot list its own hash, so it is checked by presence only.
LISTED_FILES = tuple(name for name in ENTRY_FILES if name != "SHA256SUMS.txt")


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def now_utc() -> str:
    return dt.datetime.now(tz=dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def index_path(repo: pathlib.Path) -> pathlib.Path:
    return repo / ARCHIVE_ROOT_NAME / INDEX_NAME


def load_index(repo: pathlib.Path) -> dict:
    path = index_path(repo)
    if not path.is_file():
        return {"index_version": INDEX_VERSION, "entries": []}
    index = json.loads(path.read_text(encoding="utf-8"))
    if index.get("index_version") != INDEX_VERSION:
        raise SystemExit(f"unsupported index_version: {index.get('index_version')}")
    return index


def write_index(repo: pathlib.Path, index: dict) -> None:
    path = index_path(repo)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_checksums(directory: pathlib.Path) -> pathlib.Path:
    target = directory / "SHA256SUMS.txt"
    lines = []
    for name in sorted(p.name for p in directory.iterdir() if p.is_file() and p.name != "SHA256SUMS.txt"):
        lines.append(f"{sha256_file(directory / name)}  {name}")
    target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return target


def cmd_create(args: argparse.Namespace) -> int:
    repo = pathlib.Path(args.repo).resolve()
    version = args.version
    entry_dir = repo / ARCHIVE_ROOT_NAME / version
    if entry_dir.exists():
        raise SystemExit(f"refusing to overwrite existing archive entry: {entry_dir}")
    if args.status not in ENTRY_STATUSES:
        raise SystemExit(f"unknown status: {args.status}")

    artifact = pathlib.Path(args.artifact).resolve()
    manifest_path = pathlib.Path(args.manifest).resolve()
    for required in (artifact, manifest_path, pathlib.Path(args.notes), pathlib.Path(args.start_here)):
        if not required.is_file():
            raise SystemExit(f"missing input file: {required}")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entry_dir.mkdir(parents=True)
    shutil.copy2(artifact, entry_dir / "AI-Engineering-Knowledge-Atlas.html")
    shutil.copy2(manifest_path, entry_dir / "manifest.json")
    shutil.copy2(pathlib.Path(args.notes), entry_dir / "release-notes.md")
    shutil.copy2(pathlib.Path(args.start_here), entry_dir / "开始使用.txt")

    artifact_hash = sha256_file(entry_dir / "AI-Engineering-Knowledge-Atlas.html")
    if asset_hash := manifest["artifact"]["sha256"]:
        if artifact_hash != asset_hash:
            raise SystemExit(
                "artifact hash does not match the manifest it is archived with "
                f"({artifact_hash} != {asset_hash})"
            )

    record = {
        "record_version": "1.0",
        "version": version,
        "atlas_version": manifest["release"]["atlas_version"],
        "release_type": manifest["release"]["release_type"],
        "status": args.status,
        "identity": args.identity,
        "manifest_version": manifest["manifest_version"],
        "build_id": manifest["release"]["build_id"],
        "build_date": manifest["release"]["build_date"],
        "git_commit": manifest["provenance"]["git_commit"],
        "archived_at": now_utc(),
        "artifact": {
            "filename": "AI-Engineering-Knowledge-Atlas.html",
            "bytes": (entry_dir / "AI-Engineering-Knowledge-Atlas.html").stat().st_size,
            "sha256": artifact_hash,
            "origin": args.origin,
        },
        "manifest_sha256": sha256_file(entry_dir / "manifest.json"),
        "note": args.note,
    }
    (entry_dir / "build-record.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    write_checksums(entry_dir)

    index = load_index(repo)
    if any(item["version"] == version for item in index["entries"]):
        raise SystemExit(f"index already lists {version}")
    index["entries"].append(
        {
            "version": version,
            "atlas_version": record["atlas_version"],
            "release_type": record["release_type"],
            "status": record["status"],
            "identity": record["identity"],
            "archived_at": record["archived_at"],
            "build_id": record["build_id"],
            "git_commit": record["git_commit"],
            "artifact_sha256": record["artifact"]["sha256"],
            "artifact_bytes": record["artifact"]["bytes"],
            "manifest_sha256": record["manifest_sha256"],
            "origin": args.origin,
        }
    )
    write_index(repo, index)

    print(f"archived {version} -> {entry_dir}")
    print(f"artifact sha256: {record['artifact']['sha256']}")
    print(f"status: {record['status']} (identity: {record['identity']})")
    return 0


def verify_entry(entry_dir: pathlib.Path) -> list[str]:
    problems: list[str] = []
    sums = entry_dir / "SHA256SUMS.txt"
    if not sums.is_file():
        return [f"{entry_dir.name}: SHA256SUMS.txt missing"]
    recorded: dict[str, str] = {}
    for line in sums.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split("  ", 1)
        recorded[name] = digest
    for name, digest in recorded.items():
        target = entry_dir / name
        if not target.is_file():
            problems.append(f"{entry_dir.name}: recorded file missing: {name}")
            continue
        actual = sha256_file(target)
        if actual != digest:
            problems.append(f"{entry_dir.name}: hash mismatch for {name}")
    for required in LISTED_FILES:
        if required not in recorded:
            problems.append(f"{entry_dir.name}: {required} not listed in SHA256SUMS.txt")
    record_path = entry_dir / "build-record.json"
    if record_path.is_file():
        record = json.loads(record_path.read_text(encoding="utf-8"))
        if record["artifact"]["sha256"] != recorded.get("AI-Engineering-Knowledge-Atlas.html"):
            problems.append(f"{entry_dir.name}: build-record artifact hash disagrees with SHA256SUMS.txt")
    else:
        problems.append(f"{entry_dir.name}: build-record.json missing")
    return problems


def cmd_verify(args: argparse.Namespace) -> int:
    repo = pathlib.Path(args.repo).resolve()
    root = repo / ARCHIVE_ROOT_NAME
    index = load_index(repo)
    problems: list[str] = []
    for entry in index["entries"]:
        entry_dir = root / entry["version"]
        if not entry_dir.is_dir():
            problems.append(f"{entry['version']}: archived directory missing")
            continue
        problems.extend(verify_entry(entry_dir))
        record = json.loads((entry_dir / "build-record.json").read_text(encoding="utf-8"))
        if record["artifact"]["sha256"] != entry["artifact_sha256"]:
            problems.append(f"{entry['version']}: index hash disagrees with build-record.json")
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        return 1
    print(f"archive verified: {len(index['entries'])} entr(y/ies)")
    for entry in index["entries"]:
        print(f"  {entry['version']}  {entry['status']}  {entry['artifact_sha256']}")
    return 0


def cmd_backup(args: argparse.Namespace) -> int:
    repo = pathlib.Path(args.repo).resolve()
    source = repo / ARCHIVE_ROOT_NAME
    target = pathlib.Path(args.target).resolve()
    if not source.is_dir():
        raise SystemExit("no releases/ directory to back up")
    target.mkdir(parents=True, exist_ok=True)
    copies = 0
    for entry_dir in sorted(p for p in source.iterdir() if p.is_dir()):
        if not (entry_dir / "build-record.json").is_file():
            # Templates and other non-entry directories are not archived releases.
            continue
        destination = target / entry_dir.name
        if destination.exists():
            shutil.rmtree(destination)
        shutil.copytree(entry_dir, destination)
        problems = verify_entry(destination)
        if problems:
            for problem in problems:
                print(f"FAIL {problem}")
            return 1
        copies += 1
    shutil.copy2(source / INDEX_NAME, target / INDEX_NAME)
    record = {
        "backup_version": "1.0",
        "created_at": now_utc(),
        "source": str(source),
        "entries": copies,
        "index_sha256": sha256_file(target / INDEX_NAME),
    }
    (target / "backup-record.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"backup complete: {copies} entr(y/ies) -> {target}")
    print(f"index sha256: {record['index_sha256']}")
    return 0


def cmd_restore(args: argparse.Namespace) -> int:
    backup = pathlib.Path(args.backup).resolve()
    version = args.version
    source = backup / version
    if not source.is_dir():
        raise SystemExit(f"backup does not contain {version}")
    destination = pathlib.Path(args.to).resolve() / version
    if destination.exists():
        raise SystemExit(f"refusing to overwrite restore target: {destination}")
    shutil.copytree(source, destination)
    problems = verify_entry(destination)
    if problems:
        for problem in problems:
            print(f"FAIL {problem}")
        return 1
    print(f"restored {version} -> {destination}")
    print(f"artifact sha256: {sha256_file(destination / 'AI-Engineering-Knowledge-Atlas.html')}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Append-only release archive (D-25).")
    sub = parser.add_subparsers(dest="command", required=True)

    create = sub.add_parser("create", help="archive one build as an immutable entry")
    create.add_argument("--repo", default=str(pathlib.Path(__file__).resolve().parents[2]))
    create.add_argument("--version", required=True)
    create.add_argument("--artifact", required=True)
    create.add_argument("--manifest", required=True)
    create.add_argument("--notes", required=True)
    create.add_argument("--start-here", required=True)
    create.add_argument("--status", default="candidate", choices=ENTRY_STATUSES)
    create.add_argument("--identity", required=True, help="what this entry actually is")
    create.add_argument("--origin", default="built", choices=("built", "reconstructed"))
    create.add_argument("--note", default="")
    create.set_defaults(func=cmd_create)

    verify = sub.add_parser("verify", help="verify all archived entries")
    verify.add_argument("--repo", default=str(pathlib.Path(__file__).resolve().parents[2]))
    verify.set_defaults(func=cmd_verify)

    backup = sub.add_parser("backup", help="mirror releases/ to an independent location")
    backup.add_argument("--repo", default=str(pathlib.Path(__file__).resolve().parents[2]))
    backup.add_argument("--target", required=True)
    backup.set_defaults(func=cmd_backup)

    restore = sub.add_parser("restore", help="restore one entry from a backup")
    restore.add_argument("--backup", required=True)
    restore.add_argument("--version", required=True)
    restore.add_argument("--to", required=True)
    restore.set_defaults(func=cmd_restore)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())