"""End-to-end content + build tests for Step 3.5.5 Phase A.

Coverage map (required by the Phase A brief):
- seven Pilot Modules render        -> test_pilot_modules_render_*
- Topic documents and navigation    -> test_topics_*
- search indexing of taxonomy layer -> test_taxonomy_*
- Draft / unpublished exclusion     -> test_unpublished_*
- internal reference resolution     -> test_cross_references_*
- reproducible builds               -> test_production_build_is_reproducible
"""

from __future__ import annotations

import datetime as dt
import importlib.util
import json
import pathlib
import re
import sys

import pytest
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
BUILD_DIR = REPO_ROOT / "build"
SCRIPTS_DIR = BUILD_DIR / "scripts"
for entry in (str(BUILD_DIR), str(SCRIPTS_DIR)):
    if entry not in sys.path:
        sys.path.insert(0, entry)

BUILD_DATE = dt.datetime(2026, 12, 15, tzinfo=dt.timezone.utc)

PILOT_MODULES = {
    "KA-N-000026": "Agent 架构",
    "KA-N-000030": "RAG 与知识系统",
    "KA-N-000050": "视觉语言模型",
    "KA-N-000066": "大模型强化学习",
    "KA-N-000076": "GPU 编程",
    "KA-N-000103": "视觉-语言-动作模型",
    "KA-N-000117": "工业计算机视觉",
}
PILOT_TOPICS = {
    "KA-N-000127": "KA-N-000026",
    "KA-N-000128": "KA-N-000030",
    "KA-N-000129": "KA-N-000076",
}

# Non-published Modules discovered from disk: included in Development, excluded from Production.
_STATUS_BY_MODULE = {
    path.stem: (re.search(r"^content_status:\s*\"?([A-Za-z ]+?)\"?\s*$", path.read_text(encoding="utf-8"), re.M) or [None, ""])[1]
    for path in (REPO_ROOT / "tracks").glob("**/modules/KA-N-*.md")
}
PUBLISHED_MODULES = {node_id for node_id, status in _STATUS_BY_MODULE.items() if status == "Published"}
PUBLISHED_DOC_IDS = PUBLISHED_MODULES | set(PILOT_TOPICS)
DRAFT_MODULES = set(_STATUS_BY_MODULE) - PUBLISHED_MODULES
SEARCH_BLOCK = re.compile(r'<script[^>]*id="atlas-search-index"[^>]*>(.*?)</script>', re.DOTALL)


def _load_build_cli():
    spec = importlib.util.spec_from_file_location("atlas_build_cli_phase_a", SCRIPTS_DIR / "build.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["atlas_build_cli_phase_a"] = module
    spec.loader.exec_module(module)
    return module


build_cli = _load_build_cli()


@pytest.fixture(scope="session")
def output_root(tmp_path_factory: pytest.TempPathFactory) -> pathlib.Path:
    return tmp_path_factory.mktemp("atlas-phase-a")


@pytest.fixture(scope="session")
def dev_build(output_root: pathlib.Path):
    return build_cli.build(
        REPO_ROOT,
        "development",
        build_date=BUILD_DATE,
        output_override=str(output_root / "dev" / "atlas.dev.html"),
    )


@pytest.fixture(scope="session")
def prod_build(output_root: pathlib.Path):
    return build_cli.build(
        REPO_ROOT,
        "production",
        build_date=BUILD_DATE,
        output_override=str(output_root / "prod" / "atlas.html"),
    )


@pytest.fixture(scope="session")
def dev_html(dev_build) -> str:
    return dev_build.html_path.read_text(encoding="utf-8")


@pytest.fixture(scope="session")
def prod_html(prod_build) -> str:
    return prod_build.html_path.read_text(encoding="utf-8")


def entries_of(html: str) -> list[dict]:
    match = SEARCH_BLOCK.search(html)
    assert match, "search index container is missing"
    return json.loads(match.group(1))


def article_of(html: str, node_id: str) -> str:
    match = re.search(
        rf'<article class="atlas-article" id="{node_id}".*?</article>',
        html,
        re.DOTALL,
    )
    assert match, f"no article for {node_id}"
    return match.group(0)


# --------------------------------------------------------------------------
# Rendering of the seven Pilot Modules
# --------------------------------------------------------------------------


def test_pilot_modules_render_with_the_module_template(dev_html: str) -> None:
    for node_id, name in PILOT_MODULES.items():
        article = article_of(dev_html, node_id)
        assert name in article
        for heading in ("概览", "知识范围与边界", "核心知识", "相关知识", "维护说明"):
            assert heading in article, f"{node_id} lost the '{heading}' section"


def test_pilot_modules_render_tables_and_lists(dev_html: str) -> None:
    for node_id in PILOT_MODULES:
        article = article_of(dev_html, node_id)
        assert "<table" in article, f"{node_id} has no rendered table"
        assert "<ul" in article or "<ol" in article, f"{node_id} has no rendered list"


def test_pilot_modules_render_fenced_code_with_language(dev_html: str) -> None:
    for node_id in PILOT_MODULES:
        article = article_of(dev_html, node_id)
        assert "<pre><code" in article, f"{node_id} has no rendered code block"
        assert 'class="language-' in article, f"{node_id} code block lost its language id"


def test_pilot_modules_keep_chinese_and_english_terms(dev_html: str) -> None:
    for node_id in PILOT_MODULES:
        article = article_of(dev_html, node_id)
        assert re.search(r"[\u4e00-\u9fff]{4,}", article), f"{node_id} lost Chinese prose"
        assert re.search(r"\b[A-Za-z][A-Za-z0-9\-]{4,}\b", article), f"{node_id} lost English technical terms"


def test_pilot_modules_render_a_table_of_contents(dev_html: str) -> None:
    for node_id in PILOT_MODULES:
        article = article_of(dev_html, node_id)
        assert 'class="toc"' in article, f"{node_id} has no TOC"


# --------------------------------------------------------------------------
# Topics
# --------------------------------------------------------------------------


def test_topics_render_as_articles(dev_html: str) -> None:
    for topic_id in PILOT_TOPICS:
        article = article_of(dev_html, topic_id)
        assert "Topic Overview" in article
        assert "Trade-offs" in article
        assert 'data-content-status="Published"' in article


def test_topics_are_searchable_in_development(dev_html: str) -> None:
    entries = {entry["id"]: entry for entry in entries_of(dev_html)}
    for topic_id, module_id in PILOT_TOPICS.items():
        entry = entries[topic_id]
        assert entry["type"] == "Topic"
        assert entry["layer"] == "content"
        assert entry["content_state"] == "published"
        assert entry["navigable"] is True
        assert entry["text"]
        # The parent Module keeps its own independent entry.
        assert module_id in entries


def test_topics_are_published_in_production(prod_html: str, prod_build) -> None:
    """Phase B: the three authorized Topics are published content, not taxonomy only."""
    entries = {entry["id"]: entry for entry in entries_of(prod_html)}
    for topic_id in PILOT_TOPICS:
        assert topic_id in prod_build.included_ids
        entry = entries[topic_id]
        assert entry["layer"] == "content"
        assert entry["content_state"] == "published"
        assert entry["navigable"] is True
        assert entry["text"]
        assert f'id="{topic_id}"' in prod_html


def test_navigation_links_published_topics_and_keeps_the_rest_plain(prod_html: str) -> None:
    nav = prod_html.split('<nav class="atlas-nav"', 1)[1].split("</nav>", 1)[0]
    assert nav.count('<ul class="nav-topics">') == 3
    for topic_id in PILOT_TOPICS:
        assert f'href="#{topic_id}"' in nav
    # Non-published Modules stay plain text in the navigation.
    assert nav.count('class="nav-missing"') == 118 - len(PUBLISHED_MODULES)


# --------------------------------------------------------------------------
# Taxonomy layer search metadata
# --------------------------------------------------------------------------


def test_taxonomy_entries_carry_names_aliases_and_codes(prod_html: str, nodes: list[dict]) -> None:
    entries = {entry["id"]: entry for entry in entries_of(prod_html)}
    for node in nodes:
        if node["node_type"] != "Module":
            continue
        entry = entries[node["canonical_id"]]
        assert entry["title"] == node["name_zh"]
        assert entry["title_en"] == node["name_en"]
        assert entry["code"] == node["display_code"]
        assert entry["aliases"] == list(node.get("aliases") or [])
        for alias in node.get("aliases") or []:
            assert alias in entry["keywords"]


def test_search_index_composition_is_one_entry_per_node(dev_html: str, prod_html: str) -> None:
    """Pin the index statistics quoted in the Phase A report (F.4), updated for Phase B.

    Total entries must equal one per indexed node: 7 Track + 118 Module + 3 Topic.
    Domain is intentionally not indexed. The layer split differs per mode because
    published content moves out of the taxonomy layer (D-13 / D-14).
    """
    expected_types = {"Track": 7, "Module": 118, "Topic": 3}

    for html in (dev_html, prod_html):
        entries = entries_of(html)
        assert len(entries) == 128
        assert {key: sum(1 for e in entries if e["type"] == key) for key in expected_types} == expected_types

    prod_entries = entries_of(prod_html)
    # Production: published documents move to the content layer; tracks and non-published Modules stay taxonomy.
    prod_layers = {layer: sum(1 for e in prod_entries if e["layer"] == layer) for layer in ("taxonomy", "content")}
    assert prod_layers == {"taxonomy": 128 - len(PUBLISHED_DOC_IDS), "content": len(PUBLISHED_DOC_IDS)}
    prod_content_ids = {e["id"] for e in prod_entries if e["layer"] == "content"}
    assert prod_content_ids == PUBLISHED_DOC_IDS

    dev_entries = entries_of(dev_html)
    # Development carries the Published baseline plus every Draft document on disk.
    dev_content_ids = {e["id"] for e in dev_entries if e["layer"] == "content"}
    expected_dev_content = prod_content_ids | set(DRAFT_MODULES)
    assert dev_content_ids == expected_dev_content
    dev_layers = {layer: sum(1 for e in dev_entries if e["layer"] == layer) for layer in ("taxonomy", "content")}
    assert dev_layers == {"taxonomy": 128 - len(expected_dev_content), "content": len(expected_dev_content)}
    for entries in (dev_entries, prod_entries):
        assert sum(1 for e in entries if e["layer"] == "taxonomy" and e["type"] == "Topic") == 0
    assert sum(1 for e in prod_entries if e["layer"] == "taxonomy" and e["type"] == "Module") == 118 - len(PUBLISHED_MODULES)
    assert sum(1 for e in dev_entries if e["layer"] == "taxonomy" and e["type"] == "Module") == 118 - len(PUBLISHED_MODULES) - len(DRAFT_MODULES)

    prod_entries = entries_of(prod_html)
    # Phase B: the ten published documents are the only navigable non-Track entries.
    navigable = {e["id"] for e in prod_entries if e["navigable"]}
    assert navigable == {e["id"] for e in prod_entries if e["type"] == "Track"} | PUBLISHED_DOC_IDS


def test_track_definitions_are_searchable_as_taxonomy_summary(prod_html: str, nodes: list[dict]) -> None:
    entries = {entry["id"]: entry for entry in entries_of(prod_html)}
    tracks = [node for node in nodes if node["node_type"] == "Track"]
    for node in tracks:
        entry = entries[f'track-{node["display_code"]}']
        assert entry["summary"] == node["definition"]
        assert entry["layer"] == "taxonomy"
        assert entry["text"] == ""


def test_unpublished_module_entries_expose_no_body_text(prod_html: str) -> None:
    entries = entries_of(prod_html)
    modules = [entry for entry in entries if entry["type"] == "Module"]
    assert modules
    unpublished = [entry for entry in modules if entry["content_state"] == "unpublished"]
    assert len(unpublished) == 118 - len(PUBLISHED_MODULES)
    for entry in unpublished:
        assert entry["text"] == ""
        assert entry["summary"] == ""
        assert entry["navigable"] is False
        assert entry["layer"] == "taxonomy"


def test_topic_taxonomy_metadata_survives_publication(prod_html: str) -> None:
    """D-19: Topic classification metadata stays searchable; publication adds text."""
    entries = entries_of(prod_html)
    entry = next(entry for entry in entries if entry["id"] == "KA-N-000129")
    assert entry["title"] == "CUDA 执行模型与内存层次"
    assert "CUDA Execution Model & Memory Hierarchy" in entry["keywords"]
    assert entry["code"] == "02.2.02.01"
    # Published in Phase B: searchable metadata plus body text and a real anchor.
    assert entry["layer"] == "content"
    assert entry["content_state"] == "published"
    assert entry["navigable"] is True
    assert entry["text"]


def test_search_query_hits_published_topic_with_body(prod_html: str) -> None:
    """A published Topic is searched as content, not as an empty taxonomy stub."""
    entries = entries_of(prod_html)
    query = "切分与索引"
    hits = [
        entry
        for entry in entries
        if query in entry["title"] or query in " ".join(entry["keywords"]) or query in (entry["text"] or "")
    ]
    ids = [entry["id"] for entry in hits]
    assert "KA-N-000128" in ids
    topic = next(entry for entry in hits if entry["id"] == "KA-N-000128")
    assert topic["layer"] == "content"
    assert topic["content_state"] == "published"
    assert topic["text"]


# --------------------------------------------------------------------------
# Cross references and resources
# --------------------------------------------------------------------------


def test_cross_references_resolve_in_development(dev_html: str) -> None:
    anchors = set(re.findall(r'\bid="([^"]+)"', dev_html))
    for node_id in re.findall(r'data-node-ref="(KA-N-[0-9]{6})"', dev_html):
        assert node_id in anchors


def test_topic_reference_from_parent_module_resolves(dev_html: str) -> None:
    article = article_of(dev_html, "KA-N-000026")
    assert 'data-node-ref="KA-N-000127"' in article
    assert 'href="#KA-N-000127"' in article


def test_pilot_modules_have_registered_resources(repo: pathlib.Path) -> None:
    links = yaml.safe_load((repo / "registry" / "resource_links.yaml").read_text(encoding="utf-8"))["items"]
    resources = {
        item["resource_id"]
        for item in yaml.safe_load((repo / "registry" / "resources.yaml").read_text(encoding="utf-8"))["items"]
    }
    by_node: dict[str, list[dict]] = {}
    for link in links:
        assert link["resource_id"] in resources
        by_node.setdefault(link["node_id"], []).append(link)

    for node_id in PILOT_MODULES:
        assert node_id in by_node, f"{node_id} has no resource association"
        assert any(link["featured"] for link in by_node[node_id]), f"{node_id} has no featured resource"


def test_no_duplicate_relationship_or_link(repo: pathlib.Path) -> None:
    relationships = yaml.safe_load(
        (repo / "registry" / "relationships.yaml").read_text(encoding="utf-8")
    )["items"]
    seen = set()
    for item in relationships:
        key = (item["source_node_id"], item["target_node_id"], item["relationship_type"])
        assert key not in seen, f"duplicate relationship {key}"
        seen.add(key)

    links = yaml.safe_load((repo / "registry" / "resource_links.yaml").read_text(encoding="utf-8"))["items"]
    pairs = set()
    for item in links:
        key = (item["resource_id"], item["node_id"], item["link_type"])
        assert key not in pairs, f"duplicate resource link {key}"
        pairs.add(key)


# --------------------------------------------------------------------------
# Reproducibility
# --------------------------------------------------------------------------


def test_production_build_is_reproducible(output_root: pathlib.Path) -> None:
    first = build_cli.build(
        REPO_ROOT,
        "production",
        build_date=BUILD_DATE,
        output_override=str(output_root / "repro-a" / "atlas.html"),
    )
    second = build_cli.build(
        REPO_ROOT,
        "production",
        build_date=BUILD_DATE,
        output_override=str(output_root / "repro-b" / "atlas.html"),
    )
    assert first.digest == second.digest
    assert first.html_path.read_bytes() == second.html_path.read_bytes()