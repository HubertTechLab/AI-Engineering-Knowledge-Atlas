"""V6 - Final artifact validation.

V6 does not repeat V1-V5 source checks. It inspects the generated HTML as a
product: single artifact, embedded assets, absence of network dependencies,
search index integrity, anchor resolution and global id uniqueness, per-article
table-of-contents targeting, rendered table integrity, Draft exclusion, leftover
build markers, encoding/structure, and manifest/hash consistency.
"""

from __future__ import annotations

from collections import Counter
import dataclasses
import hashlib
import json
import pathlib
import re
from typing import Any

from .common import Report

SEARCH_ID = "atlas-search-index"
SEARCH_PATTERN = re.compile(
    r'<script[^>]*id="' + SEARCH_ID + r'"[^>]*>(.*?)</script>', re.DOTALL
)
ID_PATTERN = re.compile(r'(?<![-\w])id="([^"]+)"')
ANCHOR_TAG_PATTERN = re.compile(r"<a\b[^>]*>", re.IGNORECASE)
HREF_PATTERN = re.compile(r'\bhref="([^"]+)"')
ARTICLE_PATTERN = re.compile(r'<article\b([^>]*)>(.*?)</article>', re.DOTALL)
ARTICLE_NODE_ID_PATTERN = re.compile(r'data-node-id="([^"]+)"')
STYLE_PATTERN = re.compile(r"<style[^>]*>(.*?)</style>", re.DOTALL)
SCRIPT_PATTERN = re.compile(r"<script(?![^>]*type=\"application/json\")(?![^>]*src=)[^>]*>(.*?)</script>", re.DOTALL)
TOC_PATTERN = re.compile(r'<details class="toc"[^>]*>(.*?)</details>', re.DOTALL)
PARAGRAPH_PATTERN = re.compile(r"<p\b[^>]*>(.*?)</p>", re.DOTALL)
MERMAID_RAW_PATTERN = re.compile(r'<pre><code class="language-mermaid"', re.IGNORECASE)
MERMAID_FIGURE_PATTERN = re.compile(
    r'<figure class="mermaid-diagram"[^>]*>(.*?)</figure>', re.DOTALL
)
TAG_PATTERN = re.compile(r"<[^>]+>")

EXTERNAL_PATTERNS = (
    (re.compile(r"<script[^>]+src\s*=", re.IGNORECASE), "外部 script 引用"),
    (re.compile(r"<link[^>]+href\s*=\s*[\"']?(?!#)", re.IGNORECASE), "外部 link 引用"),
    (re.compile(r"@import\s", re.IGNORECASE), "CSS @import"),
    (re.compile(r"url\(\s*[\"']?https?:", re.IGNORECASE), "CSS 远程资源"),
    (re.compile(r"<(?:img|iframe|video|audio|source|embed)[^>]+src\s*=\s*[\"']https?:", re.IGNORECASE), "远程媒体资源"),
    (re.compile(r"\bfetch\s*\(", re.IGNORECASE), "fetch 调用"),
    (re.compile(r"XMLHttpRequest", re.IGNORECASE), "XHR 调用"),
)

PLACEHOLDER_TOKENS = ("{{", "}}", "{%", "TODO", "FIXME", "XXXXXX", "待补充", "占位")

MANIFEST_KEYS = ("manifest_version", "release", "build", "coverage", "artifact", "validation")

ENTRY_KEYS = (
    "id",
    "type",
    "title",
    "text",
    "order",
    "layer",
    "content_state",
    "navigable",
    "code",
    "aliases",
    "summary",
)

# Editorial metadata that must never reach the published search index.
PRIVATE_ENTRY_KEYS = (
    "content_status",
    "review_status",
    "authors",
    "content_version",
    "last_reviewed_at",
    "source_path",
)


@dataclasses.dataclass
class ArtifactExpectation:
    mode: str
    atlas_version: str
    included_ids: set[str]
    excluded_ids: set[str]
    excluded_titles: list[str]
    search_entry_count: int
    track_count: int
    track_codes: list[str]
    modules_with_content: int
    registry_ids: set[str]
    excluded_title_nodes: dict[str, str] = dataclasses.field(default_factory=dict)
    title_collision_allowlist: list[dict[str, Any]] = dataclasses.field(default_factory=list)


def validate(
    repo: pathlib.Path,
    html_path: pathlib.Path,
    manifest_path: pathlib.Path,
    expectation: ArtifactExpectation,
    report: Report,
) -> None:
    if not html_path.is_file():
        report.error("V6-artifact", "primary HTML artifact was not produced", str(html_path))
        return

    raw = html_path.read_bytes()
    _check_single_artifact(html_path, report)
    text = _decode(raw, html_path, report)
    if text is None:
        return

    _check_embedded_assets(text, report)
    _check_no_external_dependencies(text, report)
    entries = _check_search_index(text, expectation, report)
    anchors = _check_anchors(text, entries, report)
    _check_cross_references(text, anchors, expectation, report)
    _check_no_draft_leak(text, expectation, report)
    _check_markers(text, report)
    _check_structure(text, html_path, report)
    _check_rendered_tables(text, report)
    _check_rendered_mermaid(text, report)
    _check_manifest(repo, html_path, manifest_path, raw, expectation, report)


def _check_single_artifact(html_path: pathlib.Path, report: Report) -> None:
    siblings = sorted(path.name for path in html_path.parent.glob("*.html"))
    if len(siblings) != 1:
        report.error(
            "V6-artifact",
            f"expected exactly 1 HTML artifact in {html_path.parent.name}/, found {len(siblings)}: {', '.join(siblings)}",
        )
    elif siblings[0] != html_path.name:
        report.error("V6-artifact", "unexpected primary artifact name", siblings[0])


def _decode(raw: bytes, html_path: pathlib.Path, report: Report) -> str | None:
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        report.error("V6-artifact", f"artifact is not valid UTF-8: {exc}", html_path.name)
        return None


def _check_embedded_assets(text: str, report: Report) -> None:
    styles = STYLE_PATTERN.findall(text)
    if not styles:
        report.error("V6-artifact", "no embedded <style> block found")
    elif ".atlas-sidebar" not in "".join(styles):
        report.warning("V6-artifact", "embedded stylesheet does not contain the reader layout rules")

    scripts = SCRIPT_PATTERN.findall(text)
    joined = "".join(scripts)
    if not joined.strip():
        report.error("V6-artifact", "no embedded <script> block found")
    else:
        for marker in ("atlas-search-input", "atlas-search-index"):
            if marker not in joined:
                report.error("V6-artifact", f"embedded script does not reference '{marker}'")


def _check_no_external_dependencies(text: str, report: Report) -> None:
    for pattern, label in EXTERNAL_PATTERNS:
        match = pattern.search(text)
        if match:
            snippet = match.group(0)[:80].replace("\n", " ")
            report.error("V6-artifact", f"prohibited external dependency ({label}): {snippet}")


def _check_search_index(
    text: str,
    expectation: ArtifactExpectation,
    report: Report,
) -> list[dict[str, Any]]:
    match = SEARCH_PATTERN.search(text)
    if not match:
        report.error("V6-artifact", "search index container is missing")
        return []

    payload = match.group(1).strip()
    if not payload:
        report.error("V6-artifact", "search index is empty")
        return []

    try:
        entries = json.loads(payload)
    except json.JSONDecodeError as exc:
        report.error("V6-artifact", f"search index is not valid JSON: {exc}")
        return []

    if not isinstance(entries, list):
        report.error("V6-artifact", "search index must be a JSON array")
        return []

    if len(entries) != expectation.search_entry_count:
        report.error(
            "V6-artifact",
            f"search index has {len(entries)} entries, expected {expectation.search_entry_count}",
        )

    ids: list[str] = []
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            report.error("V6-artifact", f"search entry {index} is not an object")
            continue
        missing = [key for key in ENTRY_KEYS if key not in entry]
        if missing:
            report.error("V6-artifact", f"search entry {index} is missing {', '.join(missing)}")
            continue
        ids.append(str(entry["id"]))
        if entry["type"] not in ("Module", "Topic", "Track"):
            report.error("V6-artifact", f"search entry {entry['id']} has unexpected type {entry['type']}")
        _check_entry_layers(entry, expectation, report)

    if len(set(ids)) != len(ids):
        report.error("V6-artifact", "search index contains duplicate ids")

    track_ids = {f"track-{code}" for code in expectation.track_codes}
    unknown = sorted(set(ids) - expectation.registry_ids - track_ids)
    if unknown:
        report.error("V6-artifact", f"search index contains ids outside the build: {', '.join(unknown[:5])}")

    return entries


def _check_entry_layers(
    entry: dict[str, Any],
    expectation: ArtifactExpectation,
    report: Report,
) -> None:
    """D-14: the taxonomy layer and the content layer must stay separated."""
    entry_id = str(entry.get("id", ""))
    layer = entry.get("layer")
    state = entry.get("content_state")
    navigable = entry.get("navigable")
    text = str(entry.get("text", ""))
    summary = entry.get("summary")

    if layer not in ("taxonomy", "content"):
        report.error("V6-artifact", f"search entry {entry_id} has unexpected layer {layer!r}")
        return
    if state not in ("published", "unpublished", "not_applicable"):
        report.error("V6-artifact", f"search entry {entry_id} has unexpected content_state {state!r}")
        return
    if not isinstance(navigable, bool):
        report.error("V6-artifact", f"search entry {entry_id} has non-boolean navigable flag")
        return
    if not isinstance(summary, str):
        report.error("V6-artifact", f"search entry {entry_id} has non-string summary")
        return

    # `text` is content-only; taxonomy wording must live in `summary`.
    if layer == "taxonomy" and text.strip():
        report.error("V6-artifact", f"taxonomy entry {entry_id} carries body text")
    if layer == "content" and summary.strip():
        report.error("V6-artifact", f"content entry {entry_id} carries taxonomy summary")
    if entry.get("type") == "Track" and layer == "taxonomy" and not summary.strip():
        report.error("V6-artifact", f"Track entry {entry_id} has no taxonomy summary")

    if state == "published" and layer != "content":
        report.error("V6-artifact", f"published entry {entry_id} is not in the content layer")
    if state == "unpublished" and layer != "taxonomy":
        report.error("V6-artifact", f"unpublished entry {entry_id} must stay in the taxonomy layer")
    if state == "unpublished" and text.strip():
        report.error("V6-artifact", f"unpublished entry {entry_id} carries body text")
    if state == "published" and entry_id not in expectation.included_ids:
        report.error("V6-artifact", f"published entry {entry_id} is not part of this build")
    if state == "unpublished" and entry_id in expectation.included_ids:
        report.error("V6-artifact", f"entry {entry_id} is published but marked unpublished")
    if navigable and entry_id not in expectation.included_ids and not entry_id.startswith("track-"):
        report.error("V6-artifact", f"entry {entry_id} is navigable but has no article in this build")
    if not navigable and entry_id in expectation.included_ids:
        report.error("V6-artifact", f"entry {entry_id} is published but not navigable")

    leaked = [key for key in PRIVATE_ENTRY_KEYS if key in entry]
    if leaked:
        report.error("V6-artifact", f"search entry {entry_id} exposes editorial metadata: {', '.join(leaked)}")


def _check_anchors(text: str, entries: list[dict[str, Any]], report: Report) -> set[str]:
    id_values = ID_PATTERN.findall(text)
    anchors = set(id_values)
    if not anchors:
        report.error("V6-artifact", "artifact contains no id attributes")

    duplicates = sorted(
        (anchor_id, count) for anchor_id, count in Counter(id_values).items() if count > 1
    )
    if duplicates:
        summary = ", ".join(f"{anchor_id} ({count}x)" for anchor_id, count in duplicates[:5])
        suffix = f" and {len(duplicates) - 5} more" if len(duplicates) > 5 else ""
        report.error("V6-artifact", f"duplicate id attributes found: {summary}{suffix}")

    # Only <a> tags are navigation. Scanning every href="..." in the document
    # would also match JavaScript selector strings.
    for tag in ANCHOR_TAG_PATTERN.findall(text):
        match = HREF_PATTERN.search(tag)
        if not match:
            continue
        href = match.group(1)
        if not href.startswith("#"):
            continue
        target = href[1:]
        if not target:
            report.error("V6-artifact", "empty fragment link found")
            continue
        if target not in anchors:
            report.error("V6-artifact", f"internal link target does not exist: #{target}")

    for attributes, body in ARTICLE_PATTERN.findall(text):
        article_match = ID_PATTERN.search(attributes)
        if not article_match:
            continue
        article_id = article_match.group(1)
        article_ids = set(ID_PATTERN.findall(body))
        for toc_body in TOC_PATTERN.findall(body):
            for href in HREF_PATTERN.findall(toc_body):
                if not href.startswith("#"):
                    report.error(
                        "V6-artifact",
                        f"article {article_id} TOC contains a non-fragment link: {href}",
                    )
                    continue
                target = href[1:]
                if target not in article_ids:
                    report.error(
                        "V6-artifact",
                        f"article {article_id} TOC target is outside its own content: #{target}",
                    )

    for entry in entries:
        if not isinstance(entry, dict):
            continue
        entry_id = str(entry.get("id", ""))
        navigable = bool(entry.get("navigable"))
        if navigable and entry_id not in anchors:
            report.error("V6-artifact", f"search entry has no anchor: {entry_id}")
        if not navigable and entry_id in anchors:
            report.error("V6-artifact", f"non-navigable entry leaked an anchor: {entry_id}")
    return anchors


def _check_cross_references(
    text: str,
    anchors: set[str],
    expectation: ArtifactExpectation,
    report: Report,
) -> None:
    for node_id in re.findall(r'data-node-ref="(KA-N-[0-9]{6})"', text):
        if node_id not in anchors:
            report.error("V6-artifact", f"cross-reference anchor is missing: {node_id}")

    # A mention of a node that has no document in this build is intentionally
    # left as plain text: linking it would create a dead anchor. Such mentions
    # are not broken links, but an id outside the Registry is a real defect.
    unlinked = sorted(set(re.findall(r'data-missing-node="(KA-N-[0-9]{6})"', text)))
    outside_registry = [node_id for node_id in unlinked if node_id not in expectation.registry_ids]
    for node_id in outside_registry:
        report.error("V6-artifact", f"content references an id outside the Registry: {node_id}")
    if unlinked and not outside_registry:
        report.info(
            "V6-artifact",
            f"{len(unlinked)} node mentions kept as plain text because those modules have no content yet",
        )


def _check_no_draft_leak(
    text: str,
    expectation: ArtifactExpectation,
    report: Report,
) -> None:
    for node_id in sorted(expectation.excluded_ids):
        if f'data-node-id="{node_id}"' in text:
            report.error("V6-artifact", f"non-publishable node leaked as an article: {node_id}")
        if f'id="{node_id}"' in text:
            report.error("V6-artifact", f"non-publishable node leaked as an anchor: {node_id}")

    articles: list[tuple[str | None, str]] = []
    for attributes, body in ARTICLE_PATTERN.findall(text):
        match = ARTICLE_NODE_ID_PATTERN.search(attributes)
        articles.append((match.group(1) if match else None, body))

    for title in expectation.excluded_titles:
        if not title:
            continue
        node_id = expectation.excluded_title_nodes.get(title)
        permitted: set[str] = set()
        if node_id:
            for record in expectation.title_collision_allowlist:
                if (
                    record.get("approved_status") == "Approved"
                    and record.get("decision_reference") in ("D-29", "D-30")
                    and record.get("unpublished_node_id") == node_id
                    and record.get("exact_title") == title
                ):
                    permitted.update(str(value) for value in record.get("permitted_published_node_ids", []))
        for article_node_id, body in articles:
            if title in body and article_node_id not in permitted:
                report.error(
                    "V6-artifact",
                    f"non-publishable content title leaked into an article: {title}"
                    f" (article: {article_node_id or 'unknown'})",
                )


def _check_markers(text: str, report: Report) -> None:
    for token in PLACEHOLDER_TOKENS:
        if token in text:
            report.error("V6-artifact", f"unresolved build marker or placeholder found: '{token}'")

    if re.search(r"<meta[^>]+name=\"atlas-mode\"[^>]+content=\"\"", text):
        report.error("V6-artifact", "atlas mode metadata is empty")


def _check_structure(text: str, html_path: pathlib.Path, report: Report) -> None:
    stripped = text.lstrip("\ufeff").lstrip()
    if not stripped.startswith("<!DOCTYPE html>"):
        report.error("V6-artifact", "artifact does not start with <!DOCTYPE html>")
    if '<html lang="zh-CN">' not in text:
        report.error("V6-artifact", 'artifact is missing <html lang="zh-CN">')
    if '<meta charset="utf-8">' not in text:
        report.error("V6-artifact", "artifact is missing the UTF-8 charset declaration")
    if "</html>" not in text:
        report.error("V6-artifact", "artifact has no closing </html>")
    if "\x00" in text:
        report.error("V6-artifact", "artifact contains NUL bytes")

    size = html_path.stat().st_size
    if size < 2048:
        report.error("V6-artifact", f"artifact is implausibly small: {size} bytes")
    elif size > 8 * 1024 * 1024:
        report.warning("V6-artifact", f"artifact is large for a single file: {size} bytes")
    report.info("V6-artifact", f"artifact size: {size} bytes")


def _check_rendered_tables(text: str, report: Report) -> None:
    matches: list[str] = []
    for match in PARAGRAPH_PATTERN.finditer(text):
        plain = TAG_PATTERN.sub("", match.group(1)).strip()
        if plain.startswith("|") and plain.endswith("|") and plain.count("|") >= 2:
            matches.append(plain)
    if not matches:
        return
    snippet = re.sub(r"\s+", " ", matches[0]).strip()[:120]
    report.error(
        "V6-artifact",
        f"{len(matches)} unrendered Markdown table paragraph(s) found; first: {snippet}",
    )


def _check_rendered_mermaid(text: str, report: Report) -> None:
    raw_blocks = MERMAID_RAW_PATTERN.findall(text)
    if raw_blocks:
        report.error(
            "V6-artifact",
            f"{len(raw_blocks)} unrendered Mermaid fenced block(s) found in the artifact",
        )

    figures = MERMAID_FIGURE_PATTERN.findall(text)
    for index, figure in enumerate(figures, start=1):
        if 'class="mermaid-svg"' not in figure or "mermaid-node" not in figure:
            report.error(
                "V6-artifact",
                f"Mermaid figure {index} does not contain a rendered SVG diagram",
            )


def _check_manifest(
    repo: pathlib.Path,
    html_path: pathlib.Path,
    manifest_path: pathlib.Path,
    raw: bytes,
    expectation: ArtifactExpectation,
    report: Report,
) -> None:
    if not manifest_path.is_file():
        report.error("V6-artifact", "build manifest is missing", manifest_path.name)
        return

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        report.error("V6-artifact", f"manifest is not valid JSON: {exc}", manifest_path.name)
        return

    missing = [key for key in MANIFEST_KEYS if key not in manifest]
    if missing:
        report.error("V6-artifact", f"manifest is missing keys: {', '.join(missing)}")
        return

    actual_digest = hashlib.sha256(raw).hexdigest()
    declared = str(manifest["artifact"].get("sha256", ""))
    if declared != actual_digest:
        report.error(
            "V6-artifact",
            "manifest SHA-256 does not match the artifact",
            f"declared {declared[:12]}… actual {actual_digest[:12]}…",
        )

    if manifest["artifact"].get("filename") != html_path.name:
        report.error("V6-artifact", "manifest artifact filename does not match the produced file")

    if manifest["release"].get("mode") != expectation.mode:
        report.error("V6-artifact", "manifest build mode does not match the requested mode")

    if manifest["release"].get("atlas_version") != expectation.atlas_version:
        report.error("V6-artifact", "manifest atlas version does not match config/atlas.yaml")

    coverage = manifest["coverage"]
    if coverage.get("modules_with_content") != expectation.modules_with_content:
        report.error("V6-artifact", "manifest module coverage does not match the build")
    if coverage.get("tracks") != expectation.track_count:
        report.error("V6-artifact", "manifest track count does not match the build")
    if coverage.get("search_entries") != expectation.search_entry_count:
        report.error("V6-artifact", "manifest search entry count does not match the build")

    sidecar = html_path.with_suffix(html_path.suffix + ".sha256")
    if not sidecar.is_file():
        report.warning("V6-artifact", "SHA-256 sidecar file is missing", sidecar.name)
    else:
        sidecar_text = sidecar.read_text(encoding="utf-8").strip().split()[0]
        if sidecar_text != actual_digest:
            report.error("V6-artifact", "SHA-256 sidecar does not match the artifact")