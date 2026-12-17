"""Registry-level tests: baseline counts, identity, hierarchy."""

from __future__ import annotations

import collections
import pathlib

import jsonschema
import pytest
import yaml

from conftest import BUILD_DIR, REPO_ROOT  # noqa: F401  (path bootstrap)
from validators import taxonomy_validator
from validators.common import Report


def test_node_counts_match_accepted_baseline(nodes):
    counter = collections.Counter(node["node_type"] for node in nodes)
    assert counter["Domain"] == 1
    assert counter["Track"] == 7
    assert counter["Module"] == 118
    # Step 3.5.5 Phase A adds the first Topic-level nodes; the baseline was
    # widened explicitly in config/build.yaml, not silently.
    assert counter["Topic"] == 3
    assert len(nodes) == 129


def test_canonical_ids_are_contiguous(nodes):
    ids = sorted(node["canonical_id"] for node in nodes)
    expected = [f"KA-N-{index:06d}" for index in range(1, 130)]
    assert ids == expected


def test_every_topic_parent_is_a_module(nodes):
    by_id = {node["canonical_id"]: node for node in nodes}
    topics = [node for node in nodes if node["node_type"] == "Topic"]
    assert len(topics) == 3
    for node in topics:
        assert by_id[node["parent_id"]]["node_type"] == "Module"
        assert node["display_code"].startswith(by_id[node["parent_id"]]["display_code"] + ".")


def test_every_module_parent_is_a_track(nodes):
    by_id = {node["canonical_id"]: node for node in nodes}
    for node in nodes:
        if node["node_type"] == "Module":
            parent = by_id[node["parent_id"]]
            assert parent["node_type"] == "Track"


def test_root_has_no_parent_id(nodes):
    root = next(node for node in nodes if node["node_type"] == "Domain")
    assert root["parent_id"] is None


def test_domain_and_track_are_derived_from_parent_chain(nodes):
    by_id = {node["canonical_id"]: node for node in nodes}
    module = by_id["KA-N-000030"]
    domain_id, track_id = taxonomy_validator.derive_domain_track(module, by_id)
    assert domain_id == "KA-N-000001"
    assert track_id == "KA-N-000003"


def test_every_node_matches_json_schema(nodes):
    schema = yaml.safe_load((REPO_ROOT / "schemas" / "node.schema.json").read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.Draft202012Validator.FORMAT_CHECKER)
    errors = []
    for node in nodes:
        for error in validator.iter_errors(node):
            errors.append(f"{node['canonical_id']}: {error.message}")
    assert errors == []


def test_clean_registry_has_no_blocking_issue(repo, cfg, nodes):
    report = Report()
    _, taxonomy = _load(repo)
    taxonomy_validator.validate(repo, cfg, nodes, taxonomy, report)
    assert report.blocking == []


def _load(repo: pathlib.Path):
    document = yaml.safe_load((repo / "registry" / "taxonomy.yaml").read_text(encoding="utf-8"))
    return document, document["items"]


@pytest.mark.parametrize("node_id", ["KA-N-000026", "KA-N-000030", "KA-N-000066"])
def test_pilot_nodes_are_modules(nodes, node_id):
    node = next(item for item in nodes if item["canonical_id"] == node_id)
    assert node["node_type"] == "Module"
    assert node["status"] == "Active"
    assert node["scope"]