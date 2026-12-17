"""Content contract tests for the Pilot documents (Step 3.5.5 Phase A)."""

from __future__ import annotations

import pathlib
import re

import pytest
import yaml

from validators.content_validator import (
    check_markdown_tables,
    check_mermaid_diagrams,
    split_frontmatter,
)

PILOT = {
    "KA-N-000026": "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000026.md",
    "KA-N-000030": "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000030.md",
    "KA-N-000050": "tracks/01-2-multimodal-generative-models/modules/KA-N-000050.md",
    "KA-N-000066": "tracks/02-1-llm-algorithms-post-training/modules/KA-N-000066.md",
    "KA-N-000076": "tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000076.md",
    "KA-N-000103": "tracks/03-1-embodied-ai-robotics-autonomous-driving/modules/KA-N-000103.md",
    "KA-N-000117": "tracks/03-2-industrial-ai-applications/modules/KA-N-000117.md",
}

TOPICS = {
    "KA-N-000127": "topics/KA-N-000026/KA-N-000127.md",
    "KA-N-000128": "topics/KA-N-000030/KA-N-000128.md",
    "KA-N-000129": "topics/KA-N-000076/KA-N-000129.md",
}

MODULE_SECTIONS = (
    "Module Overview",
    "Scope & Boundaries",
    "Core Knowledge",
    "Related Knowledge",
    "Maintenance Notes",
)


@pytest.mark.parametrize("node_id,relative", PILOT.items())
def test_pilot_frontmatter_is_well_formed(repo: pathlib.Path, node_id: str, relative: str):
    text = (repo / relative).read_text(encoding="utf-8")
    frontmatter, body = split_frontmatter(text)
    assert frontmatter is not None
    assert frontmatter["canonical_id"] == node_id
    assert frontmatter["content_type"] == "module"
    # Phase B: all ten authorized documents are published at their first release version.
    assert frontmatter["content_status"] == "Published"
    assert frontmatter["review_status"] == "Reviewed"
    assert frontmatter["content_version"] in {"1.0.0", "1.0.1"}
    assert body.lstrip().startswith("# ")


@pytest.mark.parametrize("node_id,relative", PILOT.items())
def test_pilot_documents_use_canonical_ids_only(repo: pathlib.Path, node_id: str, relative: str):
    text = (repo / relative).read_text(encoding="utf-8")
    nodes = yaml.safe_load((repo / "registry" / "nodes.yaml").read_text(encoding="utf-8"))["items"]
    known = {node["canonical_id"] for node in nodes}

    referenced = set(re.findall(r"KA-N-[0-9]{6}", text))
    assert referenced <= known
    assert "KA-N-000127" not in text or node_id == "KA-N-000026"


@pytest.mark.parametrize("node_id,relative", PILOT.items())
def test_pilot_documents_cover_the_module_template(repo: pathlib.Path, node_id: str, relative: str):
    text = (repo / relative).read_text(encoding="utf-8")
    for heading in MODULE_SECTIONS:
        assert heading in text, f"{node_id} is missing the '{heading}' section"


@pytest.mark.parametrize("node_id,relative", PILOT.items())
def test_pilot_documents_have_technical_density(repo: pathlib.Path, node_id: str, relative: str):
    """Every Pilot Module must exercise at least three of the required content devices."""
    text = (repo / relative).read_text(encoding="utf-8")
    devices = {
        "table": "\n|" in text,
        "code block": "```" in text,
        "cross reference": bool(re.search(r"KA-N-[0-9]{6}", text)),
        "numbered list": bool(re.search(r"^\d+\. ", text, re.MULTILINE)),
        "comparison": "权衡" in text or "对比" in text or "取舍" in text,
    }
    assert sum(devices.values()) >= 3, f"{node_id} only uses {[k for k, v in devices.items() if v]}"


@pytest.mark.parametrize("node_id,relative", TOPICS.items())
def test_topic_documents_are_registered(repo: pathlib.Path, node_id: str, relative: str):
    nodes = {
        node["canonical_id"]: node
        for node in yaml.safe_load((repo / "registry" / "nodes.yaml").read_text(encoding="utf-8"))["items"]
    }
    node = nodes[node_id]
    assert node["node_type"] == "Topic"
    assert nodes[node["parent_id"]]["node_type"] == "Module"
    assert pathlib.PurePosixPath(relative).parent.name == node["parent_id"]

    frontmatter, body = split_frontmatter((repo / relative).read_text(encoding="utf-8"))
    assert frontmatter is not None
    assert frontmatter["canonical_id"] == node_id
    assert frontmatter["content_type"] == "topic"
    assert body.lstrip().startswith("# ")
    for heading in ("Topic Overview", "Core Concepts", "Evaluation & Trade-offs", "Maintenance"):
        assert heading in body


def test_taxonomy_events_record_the_topic_creation(repo: pathlib.Path):
    events = yaml.safe_load((repo / "registry" / "taxonomy_events.yaml").read_text(encoding="utf-8"))["items"]
    created = {
        event["affected_node_ids"][0]
        for event in events
        if event["event_type"] == "Created"
    }
    assert set(TOPICS) <= created
    for event in events:
        assert event["event_id"].startswith("KA-EVT-")


def test_pilot_documents_avoid_display_codes_as_identity(repo: pathlib.Path):
    text = (repo / PILOT["KA-N-000030"]).read_text(encoding="utf-8")
    # The document may discuss display codes conceptually, but must not use a
    # bare display code as the identity of a related node.
    assert "KA-N-000031" in text


@pytest.mark.parametrize("node_id,relative", TOPICS.items())
def test_topic_frontmatter_is_well_formed(repo: pathlib.Path, node_id: str, relative: str):
    """Topics are not covered by V5, so pin the same frontmatter contract here."""
    frontmatter, _ = split_frontmatter((repo / relative).read_text(encoding="utf-8"))
    assert frontmatter is not None
    for key in (
        "canonical_id",
        "content_type",
        "content_version",
        "content_status",
        "review_status",
        "created_at",
        "updated_at",
    ):
        assert key in frontmatter, f"{node_id} frontmatter is missing '{key}'"
    # Phase B: published Topics carry the review record V5 requires of publishable content.
    assert frontmatter["content_status"] == "Published"
    assert frontmatter["review_status"] == "Reviewed"
    assert frontmatter["last_reviewed_at"] == "2026-12-15"
    assert frontmatter["content_version"] in {"1.0.0", "1.0.1"}


@pytest.mark.parametrize("node_id,relative", {**PILOT, **TOPICS}.items())
def test_documents_declare_revision_history(repo: pathlib.Path, node_id: str, relative: str):
    frontmatter, body = split_frontmatter((repo / relative).read_text(encoding="utf-8"))
    version = frontmatter["content_version"]
    assert "修订摘要" in body, f"{node_id} has no revision summary"
    assert version in body, f"{node_id} revision summary does not mention version {version}"


@pytest.mark.parametrize("node_id,relative", PILOT.items())
def test_pilot_related_knowledge_defers_to_the_registry(repo: pathlib.Path, node_id: str, relative: str):
    """Prose related-lists are broader than the registry; that must stay explicit."""
    _, body = split_frontmatter((repo / relative).read_text(encoding="utf-8"))
    assert "registry/relationships.yaml" in body, f"{node_id} does not name the relationship registry"


@pytest.mark.parametrize("node_id", sorted(PILOT))
def test_every_pilot_module_has_a_primary_source(repo: pathlib.Path, node_id: str):
    resources = {
        item["resource_id"]: item
        for item in yaml.safe_load((repo / "registry" / "resources.yaml").read_text(encoding="utf-8"))["items"]
    }
    links = [
        link
        for link in yaml.safe_load((repo / "registry" / "resource_links.yaml").read_text(encoding="utf-8"))["items"]
        if link["node_id"] == node_id
    ]
    assert links, f"{node_id} has no resource link"
    levels = {resources[link["resource_id"]]["evidence_level"] for link in links}
    assert "E1" in levels, f"{node_id} has no E1 (primary) source"


def test_markdown_table_check_accepts_escaped_pipes():
    body = "| A | B |\n|---|---|\n| x \\| y | ok |\n"
    assert check_markdown_tables(body) == []


def test_markdown_table_check_rejects_single_row_without_delimiter():
    problems = check_markdown_tables("| A | B |\n")
    assert problems and "missing header delimiter row" in problems[0]


def test_mermaid_check_accepts_supported_flowchart():
    body = (
        "```mermaid\n"
        "flowchart LR\n"
        "  A[Plan] --> B{Review}\n"
        "  B -->|approve| C[(Store)]\n"
        "  C --> A\n"
        "```\n"
    )
    assert check_mermaid_diagrams(body) == []


def test_mermaid_check_rejects_unsupported_syntax():
    body = "```mermaid\nflowchart LR\n  A --> B[missing close\n```\n"
    problems = check_mermaid_diagrams(body)
    assert problems and "invalid Mermaid diagram" in problems[0]
    assert "missing closing" in problems[0]


def test_mermaid_check_ignores_non_mermaid_fences():
    body = "```python\nflowchart LR\n  A --> B\n```\n"
    assert check_mermaid_diagrams(body) == []

ASCII_DIAGRAM_CHARS = set("─│┌┐└┘├┤┬┴┼━┃┏┓┗┛")
ASCII_ARROW_CHARS = set("→←↑↓▼▲")
FENCED_BLOCK = re.compile(r"^```([^\n]*)\n(.*?)^```", re.MULTILINE | re.DOTALL)


def _published_markdown_files(repo: pathlib.Path) -> list[pathlib.Path]:
    files = list(repo.glob("tracks/**/modules/KA-N-*.md")) + list(repo.glob("topics/**/KA-N-*.md"))
    published = []
    for path in files:
        frontmatter, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        if frontmatter and frontmatter.get("content_status") == "Published":
            published.append(path)
    return sorted(published)


def test_published_content_has_no_ascii_art_diagram_code_blocks(repo: pathlib.Path) -> None:
    """Published Mermaid diagrams must not regress to plaintext/box-drawing flowcharts."""
    offenders: list[str] = []
    for path in _published_markdown_files(repo):
        text = path.read_text(encoding="utf-8")
        for match in FENCED_BLOCK.finditer(text):
            language = match.group(1).strip().lower()
            body = match.group(2)
            if language == "mermaid":
                continue
            box_chars = sum(body.count(ch) for ch in ASCII_DIAGRAM_CHARS)
            arrow_chars = sum(body.count(ch) for ch in ASCII_ARROW_CHARS)
            is_plaintext = language in {"", "text", "txt", "plain", "plaintext", "ascii"}
            if box_chars >= 2 or (is_plaintext and arrow_chars >= 2):
                offenders.append(path.relative_to(repo).as_posix())
                break
    assert offenders == []


def test_published_ascii_diagrams_are_now_mermaid(repo: pathlib.Path) -> None:
    expected_files = {
        "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000024.md",
        "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000026.md",
        "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000027.md",
        "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000028.md",
        "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000030.md",
        "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000031.md",
        "tracks/01-2-multimodal-generative-models/modules/KA-N-000043.md",
        "tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000076.md",
        "topics/KA-N-000026/KA-N-000127.md",
        "topics/KA-N-000030/KA-N-000128.md",
        "topics/KA-N-000076/KA-N-000129.md",
    }
    for relative in expected_files:
        text = (repo / relative).read_text(encoding="utf-8")
        assert "```mermaid" in text, relative
        assert "修订摘要（1.0.1）" in text, relative
