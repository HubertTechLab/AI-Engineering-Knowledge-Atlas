"""D-29 Title Collision Allowlist regression tests."""

from __future__ import annotations

import pathlib
import sys

import yaml

BUILD_DIR = pathlib.Path(__file__).resolve().parents[1]
if str(BUILD_DIR) not in sys.path:
    sys.path.insert(0, str(BUILD_DIR))
SCRIPTS_DIR = BUILD_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from validators import artifact_validator  # noqa: E402
from validators.artifact_validator import ArtifactExpectation  # noqa: E402
from validators.common import Report  # noqa: E402
import validate as validate_cli  # noqa: E402

TITLE = "并行计算"
UNPUBLISHED = "KA-N-000079"
PERMITTED = "KA-N-000076"


def _expectation(allowlist: list[dict], titles: list[str] | None = None) -> ArtifactExpectation:
    return ArtifactExpectation(
        mode="production",
        atlas_version="0.1.0",
        included_ids={PERMITTED, "KA-N-000026"},
        excluded_ids={UNPUBLISHED},
        excluded_titles=titles or [TITLE],
        search_entry_count=1,
        track_count=1,
        track_codes=["01"],
        modules_with_content=2,
        registry_ids={UNPUBLISHED, PERMITTED, "KA-N-000026"},
        excluded_title_nodes={TITLE: UNPUBLISHED, "训练框架与运行时": "KA-N-000083"},
        title_collision_allowlist=allowlist,
    )


def _record(**overrides: object) -> dict:
    record = {
        "collision_id": "KA-TC-000002",
        "unpublished_node_id": UNPUBLISHED,
        "exact_title": TITLE,
        "permitted_published_node_ids": [PERMITTED],
        "rationale": "通用术语",
        "evidence_or_context": "已发布正文引用",
        "approved_status": "Approved",
        "created_at": "2026-12-17",
        "decision_reference": "D-29",
    }
    record.update(overrides)
    return record


def _html(article_id: str, body: str) -> str:
    return f'<html><body><article data-node-id="{article_id}"><p>{body}</p></article></body></html>'


def _leak_errors(html: str, expectation: ArtifactExpectation) -> list[str]:
    report = Report()
    artifact_validator._check_no_draft_leak(html, expectation, report)
    return [issue.message for issue in report.blocking]


def test_unregistered_title_collision_fails() -> None:
    errors = _leak_errors(_html(PERMITTED, f"前置：{TITLE}"), _expectation([]))
    assert any("non-publishable content title leaked" in message and TITLE in message for message in errors)


def test_registered_collision_in_permitted_document_passes() -> None:
    errors = _leak_errors(_html(PERMITTED, f"前置：{TITLE}"), _expectation([_record()]))
    assert errors == []


def test_same_title_in_unpermitted_document_fails() -> None:
    errors = _leak_errors(_html("KA-N-000026", f"前置：{TITLE}"), _expectation([_record()]))
    assert any("leaked into an article" in message and "KA-N-000026" in message for message in errors)


def test_different_unpublished_title_still_fails() -> None:
    expectation = _expectation([_record()], titles=[TITLE, "训练框架与运行时"])
    errors = _leak_errors(_html(PERMITTED, "训练框架与运行时"), expectation)
    assert any("训练框架与运行时" in message for message in errors)


def test_actual_unpublished_content_leakage_still_fails() -> None:
    html = (
        f'<html><body><article data-node-id="{UNPUBLISHED}"><p>正文</p></article>'
        f'<div id="{UNPUBLISHED}"></div></body></html>'
    )
    errors = _leak_errors(html, _expectation([_record()]))
    assert any("leaked as an article" in message for message in errors)
    assert any("leaked as an anchor" in message for message in errors)


def _run_validation_with_mutation(sandbox: pathlib.Path, mutate) -> Report:
    registry_rel = "registry/title_collision_allowlist.yaml"
    path = sandbox / registry_rel
    document = yaml.safe_load(path.read_text(encoding="utf-8"))
    mutate(document)
    path.write_text(yaml.safe_dump(document, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return validate_cli.run(sandbox, "validation")


def test_malformed_exception_record_fails_schema_and_semantics(sandbox: pathlib.Path) -> None:
    def mutate(document: dict) -> None:
        del document["items"][0]["rationale"]
        document["items"][0]["decision_reference"] = "D-1"

    report = _run_validation_with_mutation(sandbox, mutate)
    messages = [issue.message for issue in report.blocking]
    assert any("rationale" in message for message in messages)
    assert any("V2-schema" in issue.check for issue in report.blocking)


def test_wildcard_or_pattern_exception_cannot_bypass_validation(sandbox: pathlib.Path) -> None:
    def mutate(document: dict) -> None:
        document["items"][0]["exact_title"] = "并行*"
        document["items"][0]["permitted_published_node_ids"] = ["*"]

    report = _run_validation_with_mutation(sandbox, mutate)
    messages = [issue.message for issue in report.blocking]
    assert any("does not match" in message for message in messages)
    assert any("V2-schema" in issue.check for issue in report.blocking)


def test_draft_document_cannot_be_registered_as_permitted_published(sandbox: pathlib.Path) -> None:
    # In the final 118/118 Published state no real Draft remains, so simulate a
    # non-publishable document inside the sandbox to keep this guard covered.
    draft_doc = sandbox / "tracks/01-2-multimodal-generative-models/modules/KA-N-000044.md"
    text = draft_doc.read_text(encoding="utf-8")
    draft_doc.write_text(text.replace("content_status: \"Published\"", "content_status: \"Draft\"", 1), encoding="utf-8")

    def mutate(document: dict) -> None:
        document["items"][0]["permitted_published_node_ids"] = ["KA-N-000044"]

    report = _run_validation_with_mutation(sandbox, mutate)
    messages = [issue.message for issue in report.blocking]
    assert any("not currently publishable" in message for message in messages)


def test_unregistered_allowlist_is_not_implicitly_approved() -> None:
    unapproved = _record(approved_status="Draft")
    errors = _leak_errors(_html(PERMITTED, TITLE), _expectation([unapproved]))
    assert any(TITLE in message for message in errors)


def test_taxonomy_visibility_boundaries_unchanged(repo: pathlib.Path) -> None:
    # D-13/D-14/D-19 are covered by existing publication tests; here we assert
    # the production visibility configuration is still limited to the
    # publishable statuses and cannot be widened by the allowlist registry.
    config = yaml.safe_load((repo / "config/build.yaml").read_text(encoding="utf-8"))
    assert config["content"]["publishable_statuses"] == ["Accepted", "Published"]
    validation = yaml.safe_load((repo / "build/config/production.yaml").read_text(encoding="utf-8"))
    assert "Accepted" in str(validation)
    assert "Draft" not in config["content"]["publishable_statuses"]

def test_d30_approved_mappings_are_exact_and_scoped(repo: pathlib.Path) -> None:
    registry = yaml.safe_load((repo / "registry/title_collision_allowlist.yaml").read_text(encoding="utf-8"))
    d30 = [item for item in registry["items"] if item.get("decision_reference") == "D-30"]
    assert len(d30) == 17
    assert len(registry["items"]) == 20
    for record in d30:
        title = record["exact_title"]
        node_id = record["unpublished_node_id"]
        permitted = record["permitted_published_node_ids"]
        assert record["approved_status"] == "Approved"
        assert permitted
        expectation = _expectation([record], titles=[title])
        expectation.excluded_title_nodes[title] = node_id
        for allowed_doc in permitted:
            assert _leak_errors(_html(allowed_doc, f"引用术语：{title}"), expectation) == []
        unpermitted = next(
            candidate
            for candidate in (
                "KA-N-000026", "KA-N-000030", "KA-N-000050", "KA-N-000066",
                "KA-N-000076", "KA-N-000103", "KA-N-000117", "KA-N-000127",
                "KA-N-000128", "KA-N-000129",
            )
            if candidate not in permitted
        )
        errors = _leak_errors(_html(unpermitted, f"引用术语：{title}"), expectation)
        assert any(title in message and unpermitted in message for message in errors), node_id


def test_d30_record_without_approval_still_fails() -> None:
    record = _record(decision_reference="D-30")
    assert _leak_errors(_html(PERMITTED, TITLE), _expectation([record])) == []
    unapproved = _record(decision_reference="D-30", approved_status="Suspended")
    errors = _leak_errors(_html(PERMITTED, TITLE), _expectation([unapproved]))
    assert any(TITLE in message for message in errors)
