"""Tests for the Step 3.5.4 build pipeline.

Coverage map (required by the Step 3.5.4 brief):
- rendering               -> test_rendering_*, test_code_block_not_linkified
- navigation generation   -> test_navigation_*
- search indexing         -> test_search_index_*
- internal reference      -> test_cross_reference_*
- HTML assembly           -> test_assembly_*
- external dependency det -> test_v6_detects_*
- draft exclusion         -> test_production_excludes_*, test_v6_detects_draft_leak
- V6 validation           -> test_v6_accepts_clean_*, test_v6_detects_*
- reproducible builds     -> test_build_is_reproducible, test_build_date_changes_digest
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

import assemble  # noqa: E402
import render  # noqa: E402
from validators import artifact_validator  # noqa: E402
from validators.common import Report  # noqa: E402


def _load_build_cli():
    """Load build.py under a private name so it cannot shadow site-packages."""
    spec = importlib.util.spec_from_file_location("atlas_build_cli", SCRIPTS_DIR / "build.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["atlas_build_cli"] = module
    spec.loader.exec_module(module)
    return module


build_cli = _load_build_cli()

BUILD_DATE = dt.datetime(2026, 12, 15, tzinfo=dt.timezone.utc)

# The seven Pilot Modules of Step 3.5.5. Phase A kept them "In Review", which
# excluded them from Production; Phase B published all ten documents, so they
# now enter both Development and Production.
PILOT_MODULES = (
    "KA-N-000026",
    "KA-N-000030",
    "KA-N-000050",
    "KA-N-000066",
    "KA-N-000076",
    "KA-N-000103",
    "KA-N-000117",
)
PILOT_TOPICS = ("KA-N-000127", "KA-N-000128", "KA-N-000129")
_STATUS_BY_MODULE = {
    path.stem: (re.search(r"^content_status:\s*\"?([A-Za-z ]+?)\"?\s*$", path.read_text(encoding="utf-8"), re.M) or [None, ""])[1]
    for path in (REPO_ROOT / "tracks").glob("**/modules/KA-N-*.md")
}
PUBLISHED_MODULES = {node_id for node_id, status in _STATUS_BY_MODULE.items() if status == "Published"}
PUBLISHED_INCLUDED = PUBLISHED_MODULES | set(PILOT_TOPICS)
# Non-published Module documents enter Development only; Production includes
# exactly the currently Published documents (dynamic across Step 3.6.3 batches).
DRAFT_MODULES = set(_STATUS_BY_MODULE) - PUBLISHED_MODULES
DEV_INCLUDED = PUBLISHED_INCLUDED | DRAFT_MODULES
# Sample node used to prove that non-published modules stay out of Production.
UNPUBLISHED_SAMPLE = next((mid for mid in sorted(DRAFT_MODULES) if mid == "KA-N-000024"), next(iter(sorted(DRAFT_MODULES)), None))
_ALL_MODULE_IDS = sorted(
    item["canonical_id"]
    for item in yaml.safe_load((REPO_ROOT / "registry/nodes.yaml").read_text(encoding="utf-8"))["items"]
    if item["canonical_id"].startswith("KA-N-") and item.get("node_type") == "Module"
)
# Development includes every Draft on disk, so V6 tamper checks target a module
# that still has no document and therefore remains a taxonomy-only entry.
DEV_UNPUBLISHED_SAMPLE = next((mid for mid in _ALL_MODULE_IDS if mid not in DEV_INCLUDED), None)
PRODUCTION_STATUSES = {"Accepted", "Published", "Needs Review"}

A_TAG = re.compile(r"<a\b[^>]*>", re.IGNORECASE)
HREF = re.compile(r'href="([^"]+)"')
ID_ATTR = re.compile(r'(?<![-\w])id="([^"]+)"')
SEARCH_BLOCK = re.compile(r'<script[^>]*id="atlas-search-index"[^>]*>(.*?)</script>', re.DOTALL)


@pytest.fixture(scope="session")
def output_root(tmp_path_factory: pytest.TempPathFactory) -> pathlib.Path:
    return tmp_path_factory.mktemp("atlas-dist")


@pytest.fixture(scope="session")
def dev_build(output_root: pathlib.Path):
    return build_cli.build(
        REPO_ROOT,
        "development",
        build_date=BUILD_DATE,
        output_override=str(output_root / "dev" / "AI-Engineering-Knowledge-Atlas.dev.html"),
    )


@pytest.fixture(scope="session")
def prod_build(output_root: pathlib.Path):
    return build_cli.build(
        REPO_ROOT,
        "production",
        build_date=BUILD_DATE,
        output_override=str(output_root / "prod" / "AI-Engineering-Knowledge-Atlas.html"),
    )


@pytest.fixture(scope="session")
def dev_html(dev_build) -> str:
    return dev_build.html_path.read_text(encoding="utf-8")


@pytest.fixture(scope="session")
def prod_html(prod_build) -> str:
    return prod_build.html_path.read_text(encoding="utf-8")


def anchors_of(text: str) -> set[str]:
    return set(ID_ATTR.findall(text))


def search_entries_of(text: str) -> list[dict]:
    match = SEARCH_BLOCK.search(text)
    assert match, "search index container is missing"
    return json.loads(match.group(1))


def body_of(repo: pathlib.Path, node_id: str) -> str:
    for path in repo.glob("tracks/**/modules/*.md"):
        if path.stem == node_id:
            return path.read_text(encoding="utf-8")
    raise AssertionError(f"no document for {node_id}")


def validate_v6(result_or_path, manifest_path: pathlib.Path, expectation, html_path=None) -> Report:
    report = Report()
    artifact_validator.validate(REPO_ROOT, pathlib.Path(html_path), manifest_path, expectation, report)
    return report


def messages(report: Report) -> str:
    return " | ".join(issue.message for issue in report.issues)


# --------------------------------------------------------------------------
# Build outcomes
# --------------------------------------------------------------------------


def test_development_build_passes(dev_build) -> None:
    assert dev_build.ok, messages(dev_build.artifact_report)
    assert not dev_build.artifact_report.blocking
    assert not dev_build.source_report.blocking


def test_production_build_passes(prod_build) -> None:
    assert prod_build.ok, messages(prod_build.artifact_report)
    assert not prod_build.artifact_report.blocking


def test_build_writes_manifest_and_sidecar(dev_build) -> None:
    assert dev_build.html_path.is_file()
    assert dev_build.manifest_path.is_file()
    sidecar = dev_build.html_path.with_suffix(dev_build.html_path.suffix + ".sha256")
    assert sidecar.is_file(), "SHA-256 sidecar was not written"
    assert dev_build.digest in sidecar.read_text(encoding="utf-8")

    manifest = json.loads(dev_build.manifest_path.read_text(encoding="utf-8"))
    assert manifest["artifact"]["sha256"] == dev_build.digest
    assert manifest["artifact"]["filename"] == dev_build.html_path.name
    assert manifest["release"]["mode"] == "development"
    assert manifest["build"]["tool_versions"]["markdown-it-py"] == "3.0.0"


# --------------------------------------------------------------------------
# Rendering
# --------------------------------------------------------------------------


def test_rendering_produces_article_per_included_document(dev_html: str, dev_build) -> None:
    articles = re.findall(r'<article class="atlas-article" id="(KA-N-[0-9]{6})"', dev_html)
    assert set(articles) == DEV_INCLUDED
    assert set(articles) == set(dev_build.included_ids)


def test_rendering_keeps_chinese_and_technical_formatting(dev_html: str) -> None:
    assert "Agent 架构研究如何把模型" in dev_html
    assert "模块概览" in dev_html
    assert "<h2" in dev_html
    assert 'class="article-badges"' in dev_html


def test_rendering_preserves_fenced_code_blocks(sandbox: pathlib.Path) -> None:
    """The pilot documents contain no fenced block yet, so verify the path with one."""
    target = sandbox / "tracks" / "01-1-ai-applications-agent-systems" / "modules" / "KA-N-000026.md"
    original = target.read_text(encoding="utf-8")
    fence = '\n```python\ndef plan(goal: str) -> list[str]:\n    return [goal]\n```\n'
    target.write_text(original + fence, encoding="utf-8")

    result = build_cli.build(sandbox, "development", build_date=BUILD_DATE)
    html = result.html_path.read_text(encoding="utf-8")
    assert "<pre><code" in html
    assert "def plan(goal: str)" in html
    assert 'class="language-python"' in html
    # The fenced block must not be linkified even though it mentions no node id.
    assert "plan(goal" in html


def test_rendering_generates_toc_with_existing_targets(dev_html: str) -> None:
    anchors = anchors_of(dev_html)
    toc_links = {href[1:] for href in HREF.findall(dev_html) if href.startswith("#sec-")}
    assert toc_links, "no table-of-contents links were generated"
    assert toc_links <= anchors


def test_rendering_keeps_all_html_ids_globally_unique(dev_html: str) -> None:
    ids = ID_ATTR.findall(dev_html)
    duplicates = sorted({item for item in ids if ids.count(item) > 1})
    assert not duplicates, f"duplicate id attributes across the single-file artifact: {duplicates[:10]}"


def test_rendering_toc_links_stay_within_their_own_article(dev_html: str) -> None:
    articles = re.findall(
        r'<article class="atlas-article" id="(KA-N-[0-9]{6})"(.*?)</article>',
        dev_html,
        re.DOTALL,
    )
    assert articles
    seen_targets: set[str] = set()
    for node_id, article in articles:
        toc = re.search(r'<details class="toc"[^>]*>(.*?)</details>', article, re.DOTALL)
        assert toc, f"{node_id} has no TOC"
        article_ids = set(ID_ATTR.findall(article))
        hrefs = HREF.findall(toc.group(1))
        assert hrefs, f"{node_id} has an empty TOC"
        for href in hrefs:
            assert href.startswith(f"#sec-{node_id}-"), f"{node_id} TOC link is not namespaced: {href}"
            target = href[1:]
            assert target in article_ids, f"{node_id} TOC target does not belong to its article: {href}"
            assert target not in seen_targets, f"TOC target is shared by multiple articles: {href}"
            seen_targets.add(target)


def test_rendering_renders_markdown_tables_instead_of_literal_pipes(dev_html: str) -> None:
    article = re.search(
        r'<article class="atlas-article" id="KA-N-000009".*?</article>',
        dev_html,
        re.DOTALL,
    )
    assert article, "no article for KA-N-000009"
    body = article.group(0)
    assert '<div class="table-wrap">\n<table>' in body
    assert body.count('<div class="table-wrap">') >= 3
    assert "<th>机制 / 选择</th>" in body
    assert "<th>评估维度</th>" in body
    assert "| 机制 / 选择 |" not in body
    assert not re.search(r"<p>\s*\|[^<]*\|\s*\n\s*\|[^<]*\|", dev_html)


def test_v5_content_rejects_malformed_markdown_table(sandbox: pathlib.Path) -> None:
    target = sandbox / "tracks" / "00-cross-domain-foundations" / "modules" / "KA-N-000009.md"
    text = target.read_text(encoding="utf-8")
    mutated = text.replace("|---|---|---|\n", "", 1)
    assert mutated != text
    target.write_text(mutated, encoding="utf-8")

    with pytest.raises(build_cli.BuildAborted) as excinfo:
        build_cli.build(sandbox, "development", build_date=BUILD_DATE)
    assert "malformed Markdown table" in messages(excinfo.value.report)


def test_mermaid_renderer_outputs_static_inline_svg_without_raw_fence() -> None:
    md = render.create_markdown({})
    rendered = md.render(
        "```mermaid\n"
        "flowchart LR\n"
        "  A[Start] --> B{Ready?}\n"
        "  B -->|yes| C[(Store)]\n"
        "  C --> A\n"
        "```\n"
    )
    assert '<figure class="mermaid-diagram" data-mermaid-direction="LR">' in rendered
    assert 'class="mermaid-svg"' in rendered
    assert rendered.count('<g class="mermaid-node"') == 3
    assert rendered.count('<polygon class="mermaid-arrow"') == 3
    assert "language-mermaid" not in rendered
    assert "-->" not in rendered
    assert 'id="' not in rendered


def test_rendering_renders_all_mermaid_flowchart_blocks(dev_html: str) -> None:
    source_blocks = 0
    for pattern in ("tracks/**/modules/*.md", "topics/**/KA-N-*.md"):
        for path in REPO_ROOT.glob(pattern):
            source_blocks += len(re.findall(r"^\s*```mermaid\s*$", path.read_text(encoding="utf-8"), re.M))
    assert source_blocks == 41
    assert dev_html.count('<figure class="mermaid-diagram"') == source_blocks
    assert dev_html.count('class="mermaid-svg"') == source_blocks
    assert '<pre><code class="language-mermaid">' not in dev_html
    assert 'data-mermaid-direction="TD"' in dev_html

    article = re.search(
        r'<article class="atlas-article" id="KA-N-000036".*?</article>',
        dev_html,
        re.DOTALL,
    )
    assert article, "no article for KA-N-000036"
    body = article.group(0)
    assert '<figure class="mermaid-diagram"' in body
    assert "Risk / Uncertainty" in body
    assert "Human Review" in body
    assert "-->|" not in body


def test_v5_content_rejects_invalid_mermaid_diagram(sandbox: pathlib.Path) -> None:
    target = sandbox / "tracks" / "01-1-ai-applications-agent-systems" / "modules" / "KA-N-000036.md"
    target.write_text(
        target.read_text(encoding="utf-8")
        + "\n```mermaid\nflowchart LR\n  A --> B[missing close\n```\n",
        encoding="utf-8",
    )

    with pytest.raises(build_cli.BuildAborted) as excinfo:
        build_cli.build(sandbox, "development", build_date=BUILD_DATE)
    assert "invalid Mermaid diagram" in messages(excinfo.value.report)


def test_rendering_resolves_reference_to_included_node(sandbox: pathlib.Path) -> None:
    """A reference to another *published* node must become a working anchor."""
    target = sandbox / "tracks" / "01-1-ai-applications-agent-systems" / "modules" / "KA-N-000026.md"
    target.write_text(
        target.read_text(encoding="utf-8") + "\n参见 KA-N-000030 的相关讨论。\n",
        encoding="utf-8",
    )

    result = build_cli.build(sandbox, "development", build_date=BUILD_DATE)
    html = result.html_path.read_text(encoding="utf-8")
    assert 'data-node-ref="KA-N-000030"' in html
    assert '<a class="node-ref" href="#KA-N-000030"' in html
    assert 'data-missing-node="KA-N-000030"' not in html


def test_code_block_not_linkified() -> None:
    md = render.create_markdown({"KA-N-000030": "RAG"})
    html = md.render("```\nKA-N-000030\n```\n")
    assert "node-ref" not in html
    assert "KA-N-000030" in html


# --------------------------------------------------------------------------
# Internal reference resolution
# --------------------------------------------------------------------------


def test_cross_reference_links_only_included_nodes(dev_html: str) -> None:
    linked = set(re.findall(r'data-node-ref="(KA-N-[0-9]{6})"', dev_html))
    unlinked = set(re.findall(r'data-missing-node="(KA-N-[0-9]{6})"', dev_html))
    included = DEV_INCLUDED

    assert linked <= included
    assert not (linked & unlinked)
    # While taxonomy-only modules remain, references to them stay plain text;
    # once every module has a Draft document, no plain-text unresolved mention remains.
    if DEV_UNPUBLISHED_SAMPLE is None:
        assert unlinked == set()
    else:
        assert unlinked


def test_cross_reference_anchors_exist(dev_html: str) -> None:
    anchors = anchors_of(dev_html)
    for node_id in re.findall(r'data-node-ref="(KA-N-[0-9]{6})"', dev_html):
        assert node_id in anchors


def test_render_text_marks_unknown_ids() -> None:
    md = render.create_markdown({})
    html = md.render("look at KA-N-000024 and KA-N-000030\n")
    assert 'data-missing-node="KA-N-000024"' in html
    assert 'data-missing-node="KA-N-000030"' in html


# --------------------------------------------------------------------------
# Navigation
# --------------------------------------------------------------------------


def test_navigation_covers_all_tracks(dev_html: str, dev_build) -> None:
    track_ids = re.findall(r'data-track-id="(KA-N-[0-9]{6})"', dev_html)
    assert len(track_ids) == dev_build.counts["tracks"] == 7
    assert len(set(track_ids)) == 7


def test_navigation_lists_every_module_once(dev_html: str, dev_build) -> None:
    nav = dev_html.split('<nav class="atlas-nav"', 1)[1].split("</nav>", 1)[0]
    # Topic sub-lists are verified separately; here only the Module level counts.
    module_level = re.sub(r'<ul class="nav-topics">.*?</ul>', "", nav, flags=re.DOTALL)
    node_ids = re.findall(r'data-node-id="(KA-N-[0-9]{6})"', module_level)
    missing = re.findall(r'<span class="nav-missing"', module_level)
    assert len(node_ids) + len(missing) == dev_build.counts["modules_total"] == 118


def test_navigation_nests_topics_under_their_parent_module(dev_html: str) -> None:
    nav = dev_html.split('<nav class="atlas-nav"', 1)[1].split("</nav>", 1)[0]
    assert nav.count('<ul class="nav-topics">') == 3
    for module_id, topic_id in (
        ("KA-N-000026", "KA-N-000127"),
        ("KA-N-000030", "KA-N-000128"),
        ("KA-N-000076", "KA-N-000129"),
    ):
        block = re.search(
            rf'<a href="#{module_id}" data-node-id="{module_id}">.*?</ul>',
            nav,
            re.DOTALL,
        )
        assert block, f"module {module_id} has no topic sub-list"
        assert f'href="#{topic_id}"' in block.group(0), f"{topic_id} is not nested under {module_id}"


def test_topic_articles_are_rendered_with_their_own_anchors(dev_html: str) -> None:
    anchors = anchors_of(dev_html)
    for topic_id in PILOT_TOPICS:
        assert topic_id in anchors
        assert f'data-node-id="{topic_id}"' in dev_html


def test_navigation_links_only_existing_articles(dev_html: str) -> None:
    anchors = anchors_of(dev_html)
    for href in HREF.findall(dev_html):
        if href.startswith("#") and href[1:].startswith("KA-N-"):
            assert href[1:] in anchors


# --------------------------------------------------------------------------
# Search index
# --------------------------------------------------------------------------


def test_search_index_matches_build(dev_html: str, dev_build) -> None:
    entries = search_entries_of(dev_html)
    assert len(entries) == dev_build.search_entries
    assert len(entries) == dev_build.expectation.search_entry_count

    track_entries = [entry for entry in entries if entry["type"] == "Track"]
    module_entries = [entry for entry in entries if entry["type"] == "Module"]
    topic_entries = [entry for entry in entries if entry["type"] == "Topic"]
    assert len(track_entries) == 7
    # D-14: every eligible Module has an entry; only published ones are navigable.
    assert len(module_entries) == 118
    assert {entry["id"] for entry in topic_entries} == set(PILOT_TOPICS)
    published = {entry["id"] for entry in entries if entry["content_state"] == "published"}
    assert published == DEV_INCLUDED


def test_search_index_entries_are_well_formed(dev_html: str) -> None:
    entries = search_entries_of(dev_html)
    ids = [entry["id"] for entry in entries]
    assert len(ids) == len(set(ids))
    for entry in entries:
        assert entry["title"].strip()
        assert entry["order"] >= 1
        assert entry["layer"] in ("taxonomy", "content")
        assert entry["content_state"] in ("published", "unpublished", "not_applicable")
        assert isinstance(entry["navigable"], bool)
    # Body text of an included document must be searchable.
    agent_entry = next(entry for entry in entries if entry["id"] == "KA-N-000026")
    assert "Agent 架构" in agent_entry["title"]
    assert len(agent_entry["text"]) > 50


def test_search_index_anchors_resolve(dev_html: str) -> None:
    anchors = anchors_of(dev_html)
    for entry in search_entries_of(dev_html):
        if entry["navigable"]:
            assert entry["id"] in anchors, entry["id"]
        else:
            assert entry["id"] not in anchors, entry["id"]


def test_search_index_avoids_script_breakout(dev_html: str) -> None:
    match = SEARCH_BLOCK.search(dev_html)
    payload = match.group(1)
    assert "</script" not in payload


# --------------------------------------------------------------------------
# HTML assembly
# --------------------------------------------------------------------------


def test_assembly_is_single_self_contained_file(dev_html: str) -> None:
    assert dev_html.lstrip().startswith("<!DOCTYPE html>")
    assert '<html lang="zh-CN">' in dev_html
    assert '<meta charset="utf-8">' in dev_html
    assert dev_html.count("<style") == 1
    assert ".atlas-sidebar" in dev_html
    assert "atlas-search-input" in dev_html


def test_assembly_has_no_external_dependencies(dev_html: str) -> None:
    for pattern, label in artifact_validator.EXTERNAL_PATTERNS:
        match = pattern.search(dev_html)
        assert match is None, f"{label}: {match.group(0) if match else ''}"
    assert "http://" not in dev_html
    assert "https://" not in dev_html


def test_assembly_decodes_as_utf8(dev_build) -> None:
    raw = dev_build.html_path.read_bytes()
    assert raw.decode("utf-8")
    assert not raw.startswith(b"\xef\xbb\xbf")


# --------------------------------------------------------------------------
# Build modes and Draft exclusion
# --------------------------------------------------------------------------


def test_production_includes_only_published_content(prod_build) -> None:
    # Phase B + Step 3.6.1: the ten authorized documents are Published and must
    # be in the release build; Batch 1 Drafts stay out of Production.
    assert set(prod_build.included_ids) == PUBLISHED_INCLUDED
    assert prod_build.counts["modules_with_content"] == len(PUBLISHED_MODULES)
    assert prod_build.counts["modules_total"] == 118


def test_production_contains_the_published_bodies(prod_html: str) -> None:
    probes = {
        "KA-N-000026": "Agent 架构研究如何把模型",
        "KA-N-000030": "RAG 与知识系统研究如何把外部文档",
        "KA-N-000050": "视觉语言模型（VLM）是能同时处理图像与文本",
        "KA-N-000066": "本模块研究如何用强化学习优化大模型",
        "KA-N-000076": "GPU 编程指用并行编程模型把计算任务映射到 GPU",
        "KA-N-000103": "视觉-语言-动作模型（VLA）把视觉感知、语言指令与动作输出",
        "KA-N-000117": "工业计算机视觉指在产线、质检、装配与物流等工业环境",
        "KA-N-000127": "本主题聚焦 Agent 的",
        "KA-N-000128": "本主题讨论两件紧密耦合的事",
        "KA-N-000129": "本主题把 CUDA 的两个基础抽象讲清楚",
    }
    for node_id, sentence in probes.items():
        assert sentence in prod_html, f"published body of {node_id} is missing from production"
    articles = set(re.findall(r'<article class="atlas-article" id="(KA-N-[0-9]{6})"', prod_html))
    assert articles == PUBLISHED_INCLUDED
    # Nothing outside the authorized set may be rendered as an article.
    assert len(articles) == len(PUBLISHED_INCLUDED)


def test_development_marks_the_published_baseline(dev_html: str) -> None:
    # Phase B: all ten documents are Published, and the rendered badge records
    # the real lifecycle status instead of pretending anything else. Step 3.6.1
    # Batch 1 Drafts are visible in Development with their Draft badge.
    assert "本模块研究如何用强化学习优化大模型" in dev_html
    assert "Agent 架构研究如何把模型" in dev_html
    assert 'data-content-status="Published"' in dev_html
    if DRAFT_MODULES:
        assert 'data-content-status="Draft"' in dev_html
    else:
        assert 'data-content-status="Draft"' not in dev_html
    assert 'data-content-status="In Review"' not in dev_html


def test_validation_mode_matches_production_content(prod_build, output_root: pathlib.Path) -> None:
    validation = build_cli.build(
        REPO_ROOT,
        "validation",
        build_date=BUILD_DATE,
        output_override=str(output_root / "validation-mode" / "AI-Engineering-Knowledge-Atlas.validation.html"),
    )
    assert validation.included_ids == prod_build.included_ids
    assert validation.ok, messages(validation.artifact_report)
    assert validation.counts["modules_with_content"] == prod_build.counts["modules_with_content"]
    assert validation.digest != prod_build.digest


# --------------------------------------------------------------------------
# Reproducible builds
# --------------------------------------------------------------------------


def test_build_is_reproducible(output_root: pathlib.Path) -> None:
    first = build_cli.build(
        REPO_ROOT,
        "development",
        build_date=BUILD_DATE,
        output_override=str(output_root / "repro-a" / "atlas.html"),
    )
    second = build_cli.build(
        REPO_ROOT,
        "development",
        build_date=BUILD_DATE,
        output_override=str(output_root / "repro-b" / "atlas.html"),
    )
    assert first.digest == second.digest
    assert first.html_path.read_bytes() == second.html_path.read_bytes()


def test_build_date_changes_digest(output_root: pathlib.Path) -> None:
    other = build_cli.build(
        REPO_ROOT,
        "development",
        build_date=BUILD_DATE + dt.timedelta(days=1),
        output_override=str(output_root / "repro-c" / "atlas.html"),
    )
    baseline = build_cli.build(
        REPO_ROOT,
        "development",
        build_date=BUILD_DATE,
        output_override=str(output_root / "repro-d" / "atlas.html"),
    )
    assert other.digest != baseline.digest


# --------------------------------------------------------------------------
# V6 - final artifact validation
# --------------------------------------------------------------------------


def test_v6_accepts_clean_artifact(dev_build) -> None:
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, dev_build.html_path)
    assert not report.blocking, messages(report)


def test_v6_detects_external_script(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "external" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    tampered.write_text(
        text.replace("</head>", '<script src="https://cdn.example.com/reader.js"></script></head>', 1),
        encoding="utf-8",
    )
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "外部 script" in messages(report)


def test_v6_detects_remote_css(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "remote-css" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    payload = "<style>body{background:url(https://cdn.example.com/bg.png)}</style>"
    tampered.write_text(text.replace("</head>", payload + "</head>", 1), encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "CSS 远程资源" in messages(report)


def test_v6_detects_draft_leak(prod_build, tmp_path: pathlib.Path) -> None:
    import dataclasses

    tampered = tmp_path / "draft-leak" / prod_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = prod_build.html_path.read_text(encoding="utf-8")
    injected = (
        '<article class="atlas-article" data-node-id="KA-N-000024">'
        "<h1>LLM 基础与应用</h1></article>"
    )
    tampered.write_text(text.replace("</main>", injected + "</main>", 1), encoding="utf-8")
    # Use a synthetic expectation that treats KA-N-000024 as non-publishable even
    # after the final 118/118 publication, proving the V6 leakage rule remains active.
    expectation = dataclasses.replace(
        prod_build.expectation,
        excluded_ids=set(prod_build.expectation.excluded_ids) | {"KA-N-000024"},
    )
    report = validate_v6(None, prod_build.manifest_path, expectation, tampered)
    assert report.blocking
    report_text = messages(report)
    assert "non-publishable" in report_text or "anchor" in report_text


def test_v6_detects_broken_anchor(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "broken-anchor" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    tampered.write_text(text.replace("</main>", '<a href="#does-not-exist">x</a></main>', 1), encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "does-not-exist" in messages(report)


def test_v6_detects_duplicate_id(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "duplicate-id" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    existing_id = re.search(r'id="(sec-[^"]+)"', text)
    assert existing_id
    payload = f'<div id="{existing_id.group(1)}"></div>'
    tampered.write_text(text.replace("</main>", payload + "</main>", 1), encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "duplicate id attributes" in messages(report)


def test_v6_detects_toc_target_outside_article(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "toc-target" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    articles = list(
        re.finditer(r'<article class="atlas-article" id="(KA-N-[0-9]{6})".*?</article>', text, re.DOTALL)
    )
    first = articles[0]
    first_id = first.group(1)
    first_toc = re.search(r'<a href="#(sec-[^"]+)">', first.group(0))
    assert first_toc
    other = next(item for item in articles[1:] if f'id="sec-{first_id}-' not in item.group(0))
    other_id = re.search(r'id="(sec-[^"]+)"', other.group(0))
    assert other_id
    mutated = text.replace(
        f'<a href="#{first_toc.group(1)}">',
        f'<a href="#{other_id.group(1)}">',
        1,
    )
    tampered.write_text(mutated, encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "TOC target is outside its own content" in messages(report)


def test_v6_detects_unrendered_markdown_table(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "unrendered-table" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    payload = "<p>| 机制 | 作用 |\n| A | B |</p>"
    tampered.write_text(text.replace("</main>", payload + "</main>", 1), encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "unrendered Markdown table paragraph" in messages(report)


def test_v6_detects_unrendered_mermaid_block(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "unrendered-mermaid" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    payload = '<pre><code class="language-mermaid">flowchart LR\nA --&gt; B</code></pre>'
    tampered.write_text(text.replace("</main>", payload + "</main>", 1), encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "unrendered Mermaid fenced block" in messages(report)


def test_v6_detects_placeholder(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "placeholder" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    tampered.write_text(text.replace("</main>", "<!-- TODO: finish --></main>", 1), encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "placeholder" in messages(report)


def test_v6_detects_search_index_tampering(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "search" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    tampered.write_text(SEARCH_BLOCK.sub('<script id="atlas-search-index">[]</script>', text, count=1), encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "search index has 0 entries" in messages(report)


def test_v6_detects_manifest_digest_mismatch(dev_build, tmp_path: pathlib.Path) -> None:
    target = tmp_path / "digest" / dev_build.html_path.name
    target.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    target.write_text(text + "\n<!-- append -->\n", encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, target)
    assert "SHA-256 does not match" in messages(report)


def test_v6_detects_second_html_in_directory(dev_build, tmp_path: pathlib.Path) -> None:
    staging = tmp_path / "two-artifacts"
    staging.mkdir()
    first = staging / dev_build.html_path.name
    first.write_text(dev_build.html_path.read_text(encoding="utf-8"), encoding="utf-8")
    (staging / "stray.html").write_text("<html></html>", encoding="utf-8")
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, first)
    assert "expected exactly 1 HTML artifact" in messages(report)


# --------------------------------------------------------------------------
# D-13 / D-14 - production taxonomy visibility and two-layer search
# --------------------------------------------------------------------------


def test_production_search_covers_taxonomy_layer(prod_html: str, prod_build) -> None:
    entries = search_entries_of(prod_html)
    modules = [entry for entry in entries if entry["type"] == "Module"]
    tracks = [entry for entry in entries if entry["type"] == "Track"]

    assert len(tracks) == 7
    # D-13: every eligible Module keeps a public entry. Phase B moves the seven
    # published ones to the content layer; the remaining 111 stay taxonomical.
    assert len(modules) == prod_build.counts["modules_total"] == 118
    taxonomy_modules = [entry for entry in modules if entry["layer"] == "taxonomy"]
    content_modules = [entry for entry in modules if entry["layer"] == "content"]
    assert len(taxonomy_modules) == 118 - len(PUBLISHED_MODULES)
    assert {entry["id"] for entry in content_modules} == set(PUBLISHED_MODULES)
    assert all(entry["content_state"] == "unpublished" for entry in taxonomy_modules)
    assert all(entry["navigable"] is False for entry in taxonomy_modules)
    assert all(entry["text"] == "" for entry in taxonomy_modules)
    assert all(entry["content_state"] == "not_applicable" for entry in tracks)


def test_production_search_finds_unpublished_module(prod_html: str) -> None:
    if UNPUBLISHED_SAMPLE is None:
        pytest.skip("All 118 modules are Published; there is no unpublished module sample.")
    entries = search_entries_of(prod_html)
    entry = next(entry for entry in entries if entry["id"] == UNPUBLISHED_SAMPLE)
    nodes = {
        item["canonical_id"]: item
        for item in yaml.safe_load((REPO_ROOT / "registry" / "nodes.yaml").read_text(encoding="utf-8"))["items"]
    }
    node = nodes[UNPUBLISHED_SAMPLE]
    # Searchable public taxonomy metadata (D-13 / D-19).
    assert entry["title"] == node["name_zh"]
    assert entry["title_en"] == node["name_en"]
    assert entry["code"] == node["display_code"]
    assert node["name_zh"] in entry["keywords"]
    assert node["name_en"] in entry["keywords"]
    assert node["display_code"] in entry["keywords"]
    # But it must not be presented as published content.
    assert entry["content_state"] == "unpublished"
    assert entry["layer"] == "taxonomy"
    assert entry["navigable"] is False
    assert entry["text"] == ""


def test_production_search_entry_matches_known_query(prod_html: str) -> None:
    """A query that names a module without content still finds its taxonomy entry."""
    entries = search_entries_of(prod_html)
    query = "提示工程"
    hits = [
        entry
        for entry in entries
        if query in entry["title"]
        or query in (entry["text"] or "")
        or query in entry["title_en"]
        or query in " ".join(entry["keywords"])
    ]
    ids = {entry["id"] for entry in hits}
    assert "KA-N-000025" in ids
    entry = next(item for item in hits if item["id"] == "KA-N-000025")
    if "KA-N-000025" in PUBLISHED_MODULES:
        assert entry["content_state"] == "published"
        assert entry["layer"] == "content"
        assert entry["text"]
    else:
        assert entry["content_state"] == "unpublished"
        assert entry["layer"] == "taxonomy"
        assert entry["text"] == ""
    # Published prose that mentions the same term keeps its searchable body.
    assert any(item["content_state"] == "published" and item["text"] for item in hits)


def test_search_indexes_aliases(sandbox: pathlib.Path) -> None:
    nodes_file = sandbox / "registry" / "nodes.yaml"
    document = yaml.safe_load(nodes_file.read_text(encoding="utf-8"))
    for item in document["items"]:
        if item["canonical_id"] == "KA-N-000024":
            item["aliases"] = ["LLM 基础模型", "Foundation Models"]
    nodes_file.write_text(
        yaml.safe_dump(document, allow_unicode=True, sort_keys=False, width=4096),
        encoding="utf-8",
    )

    result = build_cli.build(sandbox, "production", build_date=BUILD_DATE)
    entries = search_entries_of(result.html_path.read_text(encoding="utf-8"))
    entry = next(entry for entry in entries if entry["id"] == "KA-N-000024")
    assert entry["aliases"] == ["LLM 基础模型", "Foundation Models"]
    assert "LLM 基础模型" in entry["keywords"]
    assert "Foundation Models" in entry["keywords"]


def test_production_search_indexes_published_bodies_only(prod_html: str) -> None:
    payload = SEARCH_BLOCK.search(prod_html).group(1)
    entries = search_entries_of(prod_html)

    published = [entry for entry in entries if entry["content_state"] == "published"]
    assert {entry["id"] for entry in published} == PUBLISHED_INCLUDED
    for entry in published:
        assert entry["layer"] == "content", entry["id"]
        assert entry["text"], f"published content of {entry['id']} is not searchable"

    # Nothing without a published document may carry body text.
    for entry in entries:
        if entry["id"] not in PUBLISHED_INCLUDED:
            assert entry["text"] == "", f"body text of {entry['id']} entered the search index"
            assert entry["content_state"] in ("unpublished", "not_applicable")
            assert entry["layer"] == "taxonomy"

    # Published prose is expected; unpublished status must not leak as a badge.
    assert "本模块研究如何用强化学习优化大模型" in payload
    assert 'data-content-status="In Review"' not in prod_html
    assert 'data-content-status="Draft"' not in prod_html
    assert 'data-content-status="Published"' in prod_html


def test_search_index_has_no_editorial_metadata(prod_html: str) -> None:
    payload = SEARCH_BLOCK.search(prod_html).group(1)
    for key in ("content_status", "review_status", "authors", "content_version", "last_reviewed_at", "source_path"):
        assert f'"{key}"' not in payload, f"editorial metadata {key} leaked into the search index"


# --------------------------------------------------------------------------
# D-15 - references to nodes without published content
# --------------------------------------------------------------------------


def test_reference_to_existing_unpublished_node_is_info(prod_build) -> None:
    report = prod_build.artifact_report
    info_messages = [
        issue.message for issue in report.issues if issue.level == "INFO" and "kept as plain text" in issue.message
    ]
    if DRAFT_MODULES:
        assert info_messages, "references to nodes without published content should be reported as INFO"
    assert not report.blocking


def test_reference_to_unknown_node_is_error(dev_build, tmp_path: pathlib.Path) -> None:
    tampered = tmp_path / "unknown-node" / dev_build.html_path.name
    tampered.parent.mkdir(parents=True)
    text = dev_build.html_path.read_text(encoding="utf-8")
    tampered.write_text(
        text.replace("</main>", '<span data-missing-node="KA-N-999999">KA-N-999999</span></main>', 1),
        encoding="utf-8",
    )
    report = validate_v6(None, dev_build.manifest_path, dev_build.expectation, tampered)
    assert "outside the Registry" in messages(report)


def test_reference_to_published_node_links(dev_html: str) -> None:
    """D-15 case 3: an existing node with included content becomes a link in Development."""
    linked = set(re.findall(r'data-node-ref="(KA-N-[0-9]{6})"', dev_html))
    assert linked <= DEV_INCLUDED


# --------------------------------------------------------------------------
# D-14 layer rules enforced by V6
# --------------------------------------------------------------------------


def _tampered_index(dev_build, tmp_path: pathlib.Path, mutate) -> Report:
    staging = tmp_path / "layer-rule" / dev_build.html_path.name
    staging.parent.mkdir(parents=True)
    entries = search_entries_of(dev_build.html_path.read_text(encoding="utf-8"))
    mutate(entries)
    payload = json.dumps(entries, ensure_ascii=False, separators=(",", ":"))
    # Use a function replacement so backslashes in LaTeX body text are not
    # interpreted as regex replacement escapes.
    text = SEARCH_BLOCK.sub(
        lambda _: '<script type="application/json" id="atlas-search-index">' + payload + "</script>",
        dev_build.html_path.read_text(encoding="utf-8"),
        count=1,
    )
    staging.write_text(text, encoding="utf-8")
    return validate_v6(None, dev_build.manifest_path, dev_build.expectation, staging)


def test_v6_detects_body_text_in_unpublished_entry(dev_build, tmp_path: pathlib.Path) -> None:
    if DEV_UNPUBLISHED_SAMPLE is None:
        pytest.skip("All knowledge modules now have Draft documents; taxonomy-only module no longer exists.")

    def mutate(entries):
        for entry in entries:
            if entry["id"] == DEV_UNPUBLISHED_SAMPLE:
                entry["text"] = "这里是被误放进去的正文"

    assert "carries body text" in messages(_tampered_index(dev_build, tmp_path, mutate))


def test_v6_detects_anchor_on_unpublished_entry(dev_build, tmp_path: pathlib.Path) -> None:
    if DEV_UNPUBLISHED_SAMPLE is None:
        pytest.skip("All knowledge modules now have Draft documents; taxonomy-only module no longer exists.")

    def mutate(entries):
        for entry in entries:
            if entry["id"] == DEV_UNPUBLISHED_SAMPLE:
                entry["navigable"] = True

    report = _tampered_index(dev_build, tmp_path, mutate)
    assert report.blocking
    assert "navigable but has no article" in messages(report) or "has no anchor" in messages(report)


def test_v6_detects_published_entry_marked_unpublished(dev_build, tmp_path: pathlib.Path) -> None:
    def mutate(entries):
        for entry in entries:
            if entry["id"] == "KA-N-000026":
                entry["content_state"] = "unpublished"
                entry["layer"] = "taxonomy"
                entry["text"] = ""

    assert "published but marked unpublished" in messages(_tampered_index(dev_build, tmp_path, mutate))


def test_v6_detects_editorial_metadata_in_entry(dev_build, tmp_path: pathlib.Path) -> None:
    def mutate(entries):
        entries[0]["review_status"] = "Pending Review"

    report = _tampered_index(dev_build, tmp_path, mutate)
    assert "exposes editorial metadata" in messages(report)


# --------------------------------------------------------------------------
# D-16 - encrypted archive deferred
# --------------------------------------------------------------------------


def test_production_profile_defers_encrypted_archive() -> None:
    profile = assemble.load_mode_profile(REPO_ROOT, "production")
    assert profile["output"]["encrypted_archive"] is False
    assert profile["output"]["encrypted_archive_status"] == "deferred"


def test_no_encryption_implementation_claimed() -> None:
    source = (BUILD_DIR / "scripts" / "release.py").read_text(encoding="utf-8")
    for token in ("pyzipper", "py7zr", "import zipfile", "zipfile.ZipFile"):
        assert token not in source, f"release.py unexpectedly implements {token}"