"""Reference integrity tests and negative cases proving the validators react."""

from __future__ import annotations

import pathlib
import re

import yaml

from conftest import load_items, new_report, save_items
from validators import content_validator, file_validator, reference_validator, taxonomy_validator

NODES = "registry/nodes.yaml"
LINKS = "registry/resource_links.yaml"
RELATIONSHIPS = "registry/relationships.yaml"
TAXONOMY = "registry/taxonomy.yaml"


def _run_reference(repo: pathlib.Path, cfg, documents: dict[str, pathlib.Path]):
    nodes = yaml.safe_load((repo / NODES).read_text(encoding="utf-8"))["items"]
    resources = yaml.safe_load((repo / "registry/resources.yaml").read_text(encoding="utf-8"))["items"]
    relationships = yaml.safe_load((repo / RELATIONSHIPS).read_text(encoding="utf-8"))["items"]
    links = yaml.safe_load((repo / LINKS).read_text(encoding="utf-8"))["items"]
    events = yaml.safe_load((repo / "registry/taxonomy_events.yaml").read_text(encoding="utf-8"))["items"]
    report = new_report()
    reference_validator.validate(repo, cfg, nodes, resources, relationships, links, events, documents, report)
    return report


def test_clean_references_have_no_blocking_issue(repo, cfg):
    nodes = yaml.safe_load((repo / NODES).read_text(encoding="utf-8"))["items"]
    report = new_report()
    documents = file_validator.validate(repo, cfg, nodes, report)
    assert report.blocking == []
    assert _run_reference(repo, cfg, documents).blocking == []


def test_duplicate_node_id_is_rejected(sandbox, cfg):
    document, items = load_items(sandbox, NODES)
    duplicate = dict(items[8])
    items.append(duplicate)
    save_items(sandbox, NODES, document)

    report = new_report()
    taxonomy_validator.validate(sandbox, cfg, items, _taxonomy(sandbox), report)
    messages = [issue.message for issue in report.blocking]
    assert any("duplicate canonical_id" in message for message in messages)


def test_unknown_parent_is_rejected(sandbox, cfg):
    document, items = load_items(sandbox, NODES)
    module = next(item for item in items if item["canonical_id"] == "KA-N-000009")
    module["parent_id"] = "KA-N-999999"
    save_items(sandbox, NODES, document)

    report = new_report()
    taxonomy_validator.validate(sandbox, cfg, items, _taxonomy(sandbox), report)
    messages = [issue.message for issue in report.blocking]
    assert any("parent_id does not resolve" in message for message in messages)


def test_self_parent_is_rejected(sandbox, cfg):
    document, items = load_items(sandbox, NODES)
    module = next(item for item in items if item["canonical_id"] == "KA-N-000009")
    module["parent_id"] = "KA-N-000009"
    save_items(sandbox, NODES, document)

    report = new_report()
    taxonomy_validator.validate(sandbox, cfg, items, _taxonomy(sandbox), report)
    messages = [issue.message for issue in report.blocking]
    assert any("own parent" in message for message in messages)


def test_dangling_resource_link_is_rejected(sandbox, cfg):
    document, items = load_items(sandbox, LINKS)
    items[0]["resource_id"] = "KA-R-999999"
    save_items(sandbox, LINKS, document)

    nodes = yaml.safe_load((sandbox / NODES).read_text(encoding="utf-8"))["items"]
    report = new_report()
    documents = file_validator.validate(sandbox, cfg, nodes, report)
    report = _run_reference(sandbox, cfg, documents)
    messages = [issue.message for issue in report.blocking]
    assert any("resource_id does not resolve" in message for message in messages)


def test_duplicate_relationship_is_rejected(sandbox, cfg):
    document, items = load_items(sandbox, RELATIONSHIPS)
    items.append(dict(items[0]))
    save_items(sandbox, RELATIONSHIPS, document)

    nodes = yaml.safe_load((sandbox / NODES).read_text(encoding="utf-8"))["items"]
    report = new_report()
    documents = file_validator.validate(sandbox, cfg, nodes, report)
    report = _run_reference(sandbox, cfg, documents)
    messages = [issue.message for issue in report.blocking]
    assert any("duplicate relationship semantics" in message for message in messages)


def test_unknown_node_reference_in_content_is_rejected(sandbox, cfg):
    target = sandbox / "tracks" / "01-1-ai-applications-agent-systems" / "modules" / "KA-N-000026.md"
    target.write_text(target.read_text(encoding="utf-8") + "\n参见 KA-N-999999。\n", encoding="utf-8")

    nodes = yaml.safe_load((sandbox / NODES).read_text(encoding="utf-8"))["items"]
    report = new_report()
    documents = file_validator.validate(sandbox, cfg, nodes, report)
    report = _run_reference(sandbox, cfg, documents)
    messages = [issue.message for issue in report.blocking]
    assert any("unknown node" in message for message in messages)


def test_module_document_in_wrong_track_is_rejected(sandbox, cfg):
    source = sandbox / "tracks" / "01-1-ai-applications-agent-systems" / "modules" / "KA-N-000026.md"
    wrong = sandbox / "tracks" / "00-cross-domain-foundations" / "modules" / "KA-N-000026.md"
    wrong.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    source.unlink()

    nodes = yaml.safe_load((sandbox / NODES).read_text(encoding="utf-8"))["items"]
    report = new_report()
    file_validator.validate(sandbox, cfg, nodes, report)
    messages = [issue.message for issue in report.blocking]
    assert any("not in the directory of its parent Track" in message for message in messages)


def _rewrite_status(text: str, status: str, review_status: str, last_reviewed: str) -> str:
    """Set the lifecycle fields regardless of the current published baseline."""
    text = re.sub(r'(?m)^content_status:.*$', f'content_status: "{status}"', text, count=1)
    text = re.sub(r'(?m)^review_status:.*$', f'review_status: "{review_status}"', text, count=1)
    text = re.sub(r'(?m)^last_reviewed_at:.*$', f'last_reviewed_at: {last_reviewed}', text, count=1)
    return text


def test_publishable_content_requires_review(sandbox, cfg):
    target = sandbox / "tracks" / "01-1-ai-applications-agent-systems" / "modules" / "KA-N-000026.md"
    text = _rewrite_status(target.read_text(encoding="utf-8"), "Published", "Pending Review", "null")
    target.write_text(text, encoding="utf-8")

    nodes = yaml.safe_load((sandbox / NODES).read_text(encoding="utf-8"))["items"]
    report = new_report()
    documents = file_validator.validate(sandbox, cfg, nodes, report)
    content_validator.validate(sandbox, cfg, nodes, documents, "validation", report)
    messages = [issue.message for issue in report.blocking]
    assert any("completed review_status" in message for message in messages)


def test_reviewed_content_still_requires_review_date(sandbox, cfg):
    target = sandbox / "tracks" / "01-1-ai-applications-agent-systems" / "modules" / "KA-N-000026.md"
    text = _rewrite_status(target.read_text(encoding="utf-8"), "Accepted", "Reviewed", "null")
    target.write_text(text, encoding="utf-8")

    nodes = yaml.safe_load((sandbox / NODES).read_text(encoding="utf-8"))["items"]
    report = new_report()
    documents = file_validator.validate(sandbox, cfg, nodes, report)
    content_validator.validate(sandbox, cfg, nodes, documents, "validation", report)
    messages = [issue.message for issue in report.blocking]
    assert any("requires last_reviewed_at" in message for message in messages)


def _taxonomy(repo: pathlib.Path):
    return yaml.safe_load((repo / TAXONOMY).read_text(encoding="utf-8"))["items"]