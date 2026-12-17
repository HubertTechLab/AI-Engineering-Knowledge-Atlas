"""Step 3.6.1 Batch 1 content contract, updated after Step 3.6.3 publication.

These tests pin the first content-production batch as Published documents with
required sections, valid Canonical and Resource references, complete
resource-link traceability, and a Backlog that stays consistent with disk status.
"""

from __future__ import annotations

import pathlib
import re
import sys
from collections import Counter

import pytest
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "build" / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from validators.content_validator import split_frontmatter  # noqa: E402

BATCH_1 = {
    "KA-N-000024": "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000024.md",
    "KA-N-000027": "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000027.md",
    "KA-N-000031": "tracks/01-1-ai-applications-agent-systems/modules/KA-N-000031.md",
    "KA-N-000044": "tracks/01-2-multimodal-generative-models/modules/KA-N-000044.md",
    "KA-N-000064": "tracks/02-1-llm-algorithms-post-training/modules/KA-N-000064.md",
    "KA-N-000086": "tracks/02-2-ai-training-inference-infrastructure/modules/KA-N-000086.md",
}
REQUIRED_SECTIONS = (
    "Module Overview",
    "Scope & Boundaries",
    "Knowledge Structure",
    "Core Knowledge",
    "Engineering Practice",
    "Learning Navigation",
    "Knowledge Resources",
    "Technology Evolution",
    "Related Knowledge",
    "Maintenance Notes",
)
PLACEHOLDER_TOKENS = ("TODO", "TBD", "FIXME", "XXXXXX", "待补充", "占位")


def _yaml(name: str) -> dict:
    return yaml.safe_load((REPO_ROOT / "registry" / name).read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def nodes_by_id() -> dict:
    return {item["canonical_id"]: item for item in _yaml("nodes.yaml")["items"]}


@pytest.fixture(scope="module")
def resources_by_id() -> dict:
    return {item["resource_id"]: item for item in _yaml("resources.yaml")["items"]}


@pytest.fixture(scope="module")
def links_by_node() -> dict[str, set[str]]:
    result: dict[str, set[str]] = {}
    for item in _yaml("resource_links.yaml")["items"]:
        result.setdefault(item["node_id"], set()).add(item["resource_id"])
    return result


@pytest.mark.parametrize("node_id,relative", BATCH_1.items())
def test_batch_1_frontmatter_is_published(node_id: str, relative: str, nodes_by_id: dict) -> None:
    assert node_id in nodes_by_id
    assert nodes_by_id[node_id]["node_type"] == "Module"
    frontmatter, body = split_frontmatter((REPO_ROOT / relative).read_text(encoding="utf-8"))
    assert frontmatter is not None
    assert frontmatter["canonical_id"] == node_id
    assert frontmatter["content_type"] == "module"
    assert frontmatter["content_status"] == "Published"
    assert frontmatter["review_status"] == "Reviewed"
    assert frontmatter["content_version"] == "1.0.1"
    assert frontmatter["authors"] == []
    assert frontmatter["last_reviewed_at"] == "2026-12-17"
    assert "修订摘要（0.1.0）" in body
    assert "修订摘要（1.0.0）" in body
    assert "修订摘要（1.0.1）" in body


@pytest.mark.parametrize("node_id,relative", BATCH_1.items())
def test_batch_1_has_required_sections(node_id: str, relative: str) -> None:
    _, body = split_frontmatter((REPO_ROOT / relative).read_text(encoding="utf-8"))
    for section in REQUIRED_SECTIONS:
        assert re.search(rf"^##\s+\d+\.\s+.*{re.escape(section)}", body, re.MULTILINE), (
            f"{node_id} missing section {section}"
        )
    for token in PLACEHOLDER_TOKENS:
        assert token not in body, f"{node_id} contains placeholder {token}"


@pytest.mark.parametrize("node_id,relative", BATCH_1.items())
def test_batch_1_references_resolve(
    node_id: str,
    relative: str,
    nodes_by_id: dict,
    resources_by_id: dict,
    links_by_node: dict[str, set[str]],
) -> None:
    _, body = split_frontmatter((REPO_ROOT / relative).read_text(encoding="utf-8"))
    node_refs = set(re.findall(r"KA-N-\d{6}", body))
    resource_refs = set(re.findall(r"KA-R-\d{6}", body))
    assert node_refs <= set(nodes_by_id), f"{node_id} references unknown node(s): {node_refs - set(nodes_by_id)}"
    assert resource_refs <= set(resources_by_id), f"{node_id} references unknown resource(s)"
    linked = links_by_node.get(node_id, set())
    assert resource_refs == linked, f"{node_id} citations and resource links diverge"
    # Evidence chain: at least one E1 source is directly linked to every Module.
    assert any(resources_by_id[rid]["evidence_level"] == "E1" for rid in linked)


def test_backlog_covers_all_118_modules(nodes_by_id: dict) -> None:
    backlog = yaml.safe_load(
        (REPO_ROOT / "reports" / "step-3.6.1-content-production-backlog.yaml").read_text(encoding="utf-8")
    )
    modules = {node_id for node_id, node in nodes_by_id.items() if node["node_type"] == "Module"}
    items = backlog["items"]
    assert len(items) == 118
    assert {item["canonical_id"] for item in items} == modules
    counts = Counter(item["content_status"] for item in items)
    assert set(counts) <= {"Published", "Accepted", "Draft", "Missing"}
    assert sum(counts.values()) == 118
    assert backlog["status_counts"].get("Published", 0) == counts.get("Published", 0)
    assert backlog["status_counts"].get("Draft", 0) == counts.get("Draft", 0)
    assert backlog["status_counts"].get("Missing", 0) == counts.get("Missing", 0)
    assert set(BATCH_1) <= {item["canonical_id"] for item in items if item["content_status"] == "Published"}
    # Backlog status must match actual Markdown frontmatter on disk.
    disk_status = {}
    for item in items:
        path = REPO_ROOT / item["content_path"]
        assert path.is_file(), item["canonical_id"]
        frontmatter, _ = split_frontmatter(path.read_text(encoding="utf-8"))
        assert frontmatter is not None
        disk_status[item["canonical_id"]] = frontmatter["content_status"]
        assert item["content_status"] == frontmatter["content_status"], item["canonical_id"]
    assert set(disk_status) == modules
    for item in items:
        for field in (
            "canonical_id", "display_code", "track", "module_name_zh", "module_name_en",
            "content_status", "existing_resources", "priority", "depth_level",
            "dependencies", "content_gap", "production_priority", "rationale",
        ):
            assert field in item, f"backlog item missing {field}"
        assert isinstance(item["production_priority"], int) and item["production_priority"] >= 0
