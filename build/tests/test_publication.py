"""Publication regressions for the authorized Published Module and Topic set.

These tests track the repository's Published state dynamically:

- every document with content_status == Published is rendered in Production;
- every Module has a document (118/118), and non-Published documents remain
  out of the Published article set;
- published prose is searchable, unpublished nodes expose no body text;
- no review identity or internal review status leaks into the artifact.
"""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
import pathlib
import re
import sys

import pytest

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
BUILD_DIR = REPO_ROOT / "build"
SCRIPTS_DIR = BUILD_DIR / "scripts"
for entry in (str(BUILD_DIR), str(SCRIPTS_DIR)):
    if entry not in sys.path:
        sys.path.insert(0, entry)

from validators.content_validator import split_frontmatter  # noqa: E402

BUILD_DATE = dt.datetime(2026, 12, 15, tzinfo=dt.timezone.utc)
PILOT = {
    "KA-N-000026", "KA-N-000030", "KA-N-000050", "KA-N-000066",
    "KA-N-000076", "KA-N-000103", "KA-N-000117",
    "KA-N-000127", "KA-N-000128", "KA-N-000129",
}
PUBLICATION_DATE = "2026-12-15"
STEP_3_6_3_DATE = "2026-12-17"
FIRST_RELEASE_VERSION = "1.0.0"
TABLE_SYNTAX_FIX_VERSION = "1.0.1"
SEARCH_BLOCK = re.compile(r'<script[^>]*id="atlas-search-index"[^>]*>(.*?)</script>', re.DOTALL)


def documents_on_disk(repo: pathlib.Path) -> dict[str, pathlib.Path]:
    return {path.stem: path for path in repo.glob("tracks/**/modules/KA-N-*.md")} | {
        path.stem: path for path in repo.glob("topics/**/KA-N-*.md")
    }


def _statuses() -> dict[str, str]:
    result = {}
    for node_id, path in documents_on_disk(REPO_ROOT).items():
        frontmatter, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        result[node_id] = (frontmatter or {}).get("content_status", "")
    return result


_STATUS = _statuses()
AUTHORIZED = {
    node_id: documents_on_disk(REPO_ROOT)[node_id].relative_to(REPO_ROOT).as_posix()
    for node_id, status in _STATUS.items()
    if status == "Published"
}
NON_PUBLISHED = {node_id: status for node_id, status in _STATUS.items() if status != "Published"}
TOTAL_DOCUMENTS = len(_STATUS)


def _load_build_cli():
    spec = importlib.util.spec_from_file_location("atlas_build_cli_phase_b", SCRIPTS_DIR / "build.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["atlas_build_cli_phase_b"] = module
    spec.loader.exec_module(module)
    return module


build_cli = _load_build_cli()


@pytest.fixture(scope="module")
def prod_build(tmp_path_factory: pytest.TempPathFactory):
    output = tmp_path_factory.mktemp("atlas-phase-b") / "atlas.html"
    return build_cli.build(REPO_ROOT, "production", build_date=BUILD_DATE, output_override=str(output))


@pytest.fixture(scope="module")
def prod_html(prod_build) -> str:
    return prod_build.html_path.read_text(encoding="utf-8")


def test_published_scope_matches_disk_status(repo: pathlib.Path) -> None:
    published = {}
    for node_id, path in documents_on_disk(repo).items():
        frontmatter, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        assert frontmatter is not None, node_id
        if frontmatter.get("content_status") == "Published":
            published[node_id] = path.relative_to(repo).as_posix()
    assert published == AUTHORIZED
    assert PILOT <= set(published)
    assert TOTAL_DOCUMENTS == 121
    assert set(_STATUS) == set(published) | set(NON_PUBLISHED)


@pytest.mark.parametrize("node_id,relative", sorted(AUTHORIZED.items()))
def test_published_frontmatter_is_consistent(repo: pathlib.Path, node_id: str, relative: str) -> None:
    frontmatter, body = split_frontmatter((repo / relative).read_text(encoding="utf-8"))
    assert frontmatter is not None
    expected_date = PUBLICATION_DATE if node_id in PILOT else STEP_3_6_3_DATE
    assert frontmatter["content_status"] == "Published"
    assert frontmatter["review_status"] == "Reviewed"
    assert frontmatter["last_reviewed_at"] == expected_date
    assert frontmatter["updated_at"] in {expected_date, STEP_3_6_3_DATE}
    version = frontmatter["content_version"]
    assert version in {FIRST_RELEASE_VERSION, TABLE_SYNTAX_FIX_VERSION}
    assert f"修订摘要（{version}）" in body
    if version == TABLE_SYNTAX_FIX_VERSION:
        assert f"修订摘要（{FIRST_RELEASE_VERSION}）" in body
    assert frontmatter.get("authors") == []
    assert "reviewer" not in frontmatter


def test_published_content_version_distribution(repo: pathlib.Path) -> None:
    versions: dict[str, int] = {}
    for _, relative in AUTHORIZED.items():
        frontmatter, _ = split_frontmatter((repo / relative).read_text(encoding="utf-8"))
        assert frontmatter is not None
        version = str(frontmatter["content_version"])
        versions[version] = versions.get(version, 0) + 1
    assert versions == {FIRST_RELEASE_VERSION: 18, TABLE_SYNTAX_FIX_VERSION: 103}


def test_all_modules_have_documents_and_non_published_states_are_valid(repo: pathlib.Path, nodes: list[dict]) -> None:
    with_document = set(documents_on_disk(repo))
    modules = {node["canonical_id"] for node in nodes if node["node_type"] == "Module"}
    assert modules <= with_document
    assert len(modules) == 118
    for node_id, state in NON_PUBLISHED.items():
        frontmatter, _ = split_frontmatter(documents_on_disk(repo)[node_id].read_text(encoding="utf-8"))
        assert frontmatter is not None
        assert state in {"Draft", "In Review", "Accepted"}
        if state == "Draft":
            assert frontmatter["review_status"] == "Not Reviewed"
            assert frontmatter["content_version"] == "0.1.0"
        elif state == "Accepted":
            assert frontmatter["review_status"] == "Reviewed"
            assert frontmatter["content_version"] in {"0.1.0", "0.1.1", "0.2.0"}
        else:
            assert frontmatter["review_status"] in {"Reviewed", "Pending Review"}


def test_production_renders_all_published_documents(prod_html: str, prod_build) -> None:
    assert set(prod_build.included_ids) == set(AUTHORIZED)
    articles = set(re.findall(r'<article class="atlas-article" id="(KA-N-[0-9]{6})"', prod_html))
    assert articles == set(AUTHORIZED)
    published_modules = [node_id for node_id in AUTHORIZED if node_id not in {"KA-N-000127", "KA-N-000128", "KA-N-000129"}]
    assert prod_build.counts["modules_with_content"] == len(published_modules)


def test_production_articles_carry_published_status_and_version(prod_html: str, repo: pathlib.Path) -> None:
    for node_id, relative in AUTHORIZED.items():
        block = re.search(
            rf'<article class="atlas-article" id="{node_id}".*?</article>',
            prod_html,
            re.DOTALL,
        )
        assert block, f"no article for {node_id}"
        article = block.group(0)
        frontmatter, _ = split_frontmatter((repo / relative).read_text(encoding="utf-8"))
        assert frontmatter is not None
        version = str(frontmatter["content_version"])
        assert version in {FIRST_RELEASE_VERSION, TABLE_SYNTAX_FIX_VERSION}
        assert 'data-content-status="Published"' in article
        assert f"内容版本 {version}" in article
        assert f"修订摘要（{version}）" in article


def test_production_keeps_unpublished_nodes_taxonomy_only(prod_html: str) -> None:
    entries = json.loads(SEARCH_BLOCK.search(prod_html).group(1))
    unpublished = [entry for entry in entries if entry["content_state"] == "unpublished"]
    assert len(unpublished) == TOTAL_DOCUMENTS - len(AUTHORIZED)
    for entry in unpublished:
        assert entry["id"] in NON_PUBLISHED
        assert entry["layer"] == "taxonomy"
        assert entry["navigable"] is False
        assert entry["text"] == ""
        assert entry["summary"] == ""


def test_production_exposes_no_review_identity_or_status(prod_html: str, prod_build) -> None:
    payload = SEARCH_BLOCK.search(prod_html).group(1)
    for key in ("review_status", "authors", "reviewer", "last_reviewed_at"):
        assert f'"{key}"' not in payload
    assert "Pending Review" not in prod_html
    assert "Not Reviewed" not in prod_html
    manifest = json.loads(prod_build.manifest_path.read_text(encoding="utf-8"))
    assert "reviewer" not in json.dumps(manifest, ensure_ascii=False)


def test_article_metadata_exposes_no_editorial_or_review_fields(prod_html: str) -> None:
    badges = re.findall(r'<ul class="article-badges">(.*?)</ul>', prod_html, re.DOTALL)
    metas = re.findall(r'<p class="article-meta">(.*?)</p>', prod_html, re.DOTALL)
    assert len(badges) == len(AUTHORIZED)
    assert len(metas) == len(AUTHORIZED)

    for chunk in badges + metas:
        for label in ("优先级", "深度", "成熟度"):
            assert label not in chunk, chunk
        assert "审查" not in chunk, chunk
        assert PUBLICATION_DATE not in chunk, chunk
        assert STEP_3_6_3_DATE not in chunk, chunk
        assert "reviewer" not in chunk.lower(), chunk

    for chunk in metas:
        assert chunk.count(" · ") == 1, chunk
        assert re.match(r'^KA-N-[0-9]{6} · ', chunk), chunk


def test_production_published_bodies_are_searchable(prod_html: str) -> None:
    entries = json.loads(SEARCH_BLOCK.search(prod_html).group(1))
    published = [entry for entry in entries if entry["content_state"] == "published"]
    assert {entry["id"] for entry in published} == set(AUTHORIZED)
    for entry in published:
        assert entry["text"], entry["id"]
        assert entry["summary"] == ""
        assert entry["navigable"] is True