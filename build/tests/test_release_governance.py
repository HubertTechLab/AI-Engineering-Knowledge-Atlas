"""Release governance regressions: version semantics (D-20) and Manifest v2 (D-22).

These tests pin three things the release review depends on:

- every version identifier has exactly one source of truth and one meaning;
- the manifest declares those identifiers (plus content statistics and Git
  provenance) without duplicating a concept under two names;
- the manifest stays consistent with the artifact it describes.
"""

from __future__ import annotations

import importlib.util
import json
import pathlib
import re
import subprocess
import sys

import jsonschema
import pytest
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
BUILD_DIR = REPO_ROOT / "build"
SCRIPTS_DIR = BUILD_DIR / "scripts"
for entry in (str(BUILD_DIR), str(SCRIPTS_DIR)):
    if entry not in sys.path:
        sys.path.insert(0, entry)

from validators.content_validator import split_frontmatter  # noqa: E402

BUILD_DATE = "2026-12-15T13:59:00Z"
VERSION_KEYS = {
    "atlas_version",
    "roadmap_version",
    "node_specification_version",
    "registry_schema_version",
    "registry_version",
    "content_template_version",
}


def _load_build_cli():
    spec = importlib.util.spec_from_file_location("atlas_build_cli_release", SCRIPTS_DIR / "build.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["atlas_build_cli_release"] = module
    spec.loader.exec_module(module)
    return module


build_cli = _load_build_cli()


@pytest.fixture(scope="module")
def prod_build(tmp_path_factory: pytest.TempPathFactory):
    import datetime as dt

    output = tmp_path_factory.mktemp("atlas-release") / "atlas.html"
    return build_cli.build(
        REPO_ROOT,
        "production",
        build_date=dt.datetime.fromisoformat(BUILD_DATE.replace("Z", "+00:00")),
        output_override=str(output),
    )


@pytest.fixture(scope="module")
def manifest(prod_build) -> dict:
    return json.loads(prod_build.manifest_path.read_text(encoding="utf-8"))


def test_each_version_is_declared_once_in_config() -> None:
    config = yaml.safe_load((REPO_ROOT / "config" / "atlas.yaml").read_text(encoding="utf-8"))
    assert set(config["versions"]) == VERSION_KEYS
    assert config["release"]["release_type"] in {"preview", "stable", "hotfix"}
    # D-20: 0.x is preview. A 0.x atlas must not claim to be stable.
    if config["versions"]["atlas_version"].startswith("0."):
        assert config["release"]["release_type"] == "preview"


def test_taxonomy_version_has_a_single_source() -> None:
    taxonomy = yaml.safe_load((REPO_ROOT / "registry" / "taxonomy.yaml").read_text(encoding="utf-8"))
    assert taxonomy["items"][0]["taxonomy_version"]
    nodes = yaml.safe_load((REPO_ROOT / "registry" / "nodes.yaml").read_text(encoding="utf-8"))
    # nodes.yaml carries no registry-level version at all: item-level `version`
    # is the Node Record Version, not the Registry Version.
    assert "version" not in nodes
    assert all("version" in node for node in nodes["items"])


def test_manifest_validates_against_its_schema(manifest: dict) -> None:
    schema = json.loads((REPO_ROOT / "schemas" / "manifest.schema.json").read_text(encoding="utf-8"))
    jsonschema.validate(instance=manifest, schema=schema)
    assert manifest["manifest_version"] == "2.0"


def test_manifest_versions_match_their_sources(manifest: dict) -> None:
    config = yaml.safe_load((REPO_ROOT / "config" / "atlas.yaml").read_text(encoding="utf-8"))
    taxonomy = yaml.safe_load((REPO_ROOT / "registry" / "taxonomy.yaml").read_text(encoding="utf-8"))
    release = manifest["release"]
    for key, value in config["versions"].items():
        assert release[key] == value, key
    assert release["taxonomy_version"] == taxonomy["items"][0]["taxonomy_version"]
    assert release["release_type"] == config["release"]["release_type"]


def test_manifest_does_not_duplicate_a_version_concept(manifest: dict) -> None:
    # v2 replaced the ambiguous "schema_version" with "registry_schema_version".
    assert "schema_version" not in manifest["release"]
    assert manifest["release"]["registry_schema_version"]
    # No internal review metadata may leak into a published manifest.
    payload = json.dumps(manifest, ensure_ascii=False)
    for key in ("review_status", "last_reviewed_at", "reviewer", "authors"):
        assert key not in payload


def test_manifest_content_statistics_are_truthful(manifest: dict, repo: pathlib.Path) -> None:
    published = {}
    published_modules = 0
    published_topics = 0
    for path in list(repo.glob("tracks/**/modules/KA-N-*.md")) + list(repo.glob("topics/**/KA-N-*.md")):
        frontmatter, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        if frontmatter and frontmatter.get("content_status") == "Published":
            published[path.stem] = frontmatter["content_version"]
            if "modules" in path.parts:
                published_modules += 1
            else:
                published_topics += 1
    content = manifest["content"]
    assert content["published_documents"] == len(published)
    assert content["published_modules"] == published_modules
    assert content["published_topics"] == published_topics
    assert content["unpublished_modules"] == manifest["coverage"]["modules_total"] - published_modules
    assert published_modules + (manifest["coverage"]["modules_total"] - published_modules) == 118
    expected_versions: dict[str, int] = {}
    for version in published.values():
        expected_versions[version] = expected_versions.get(version, 0) + 1
    assert content["content_versions"] == expected_versions


def test_manifest_records_git_provenance(manifest: dict) -> None:
    provenance = manifest["provenance"]
    commit = provenance["git_commit"]
    if commit is not None:
        assert re.fullmatch(r"[0-9a-f]{7,40}", commit)
        head = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        ).stdout.strip()
        assert commit == head
    assert isinstance(provenance["git_dirty"], bool)


def test_manifest_describes_the_artifact_it_built(manifest: dict, prod_build) -> None:
    artifact = manifest["artifact"]
    assert artifact["filename"] == prod_build.html_path.name
    assert artifact["bytes"] == prod_build.html_path.stat().st_size
    assert artifact["sha256"] == prod_build.digest
    sidecar = prod_build.html_path.with_suffix(prod_build.html_path.suffix + ".sha256")
    assert prod_build.digest in sidecar.read_text(encoding="utf-8")
    assert manifest["validation"]["artifact_v6"] == "passed"