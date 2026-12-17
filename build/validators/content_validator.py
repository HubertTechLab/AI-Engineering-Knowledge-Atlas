"""V5 - Content validation.

Validates Markdown frontmatter against the content contract, checks status
legality, section presence for modules, detects leftover placeholders, rejects
malformed pipe tables that would render as literal text, and validates that
Mermaid fences stay inside the build-time renderer's supported subset.
Content correctness is NOT judged here: passing this layer is not acceptance.
"""

from __future__ import annotations

import pathlib
import re
import sys
from typing import Any

import yaml

from .common import Report

SEMVER = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")
DATE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
FENCE_OPEN = re.compile(r"^\s*(`{3,}|~{3,})")

REQUIRED_FRONTMATTER = (
    "canonical_id",
    "content_type",
    "content_version",
    "content_status",
    "review_status",
    "created_at",
    "updated_at",
)


def split_frontmatter(text: str) -> tuple[dict[str, Any] | None, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            raw = "\n".join(lines[1:index])
            body = "\n".join(lines[index + 1 :])
            try:
                data = yaml.safe_load(raw)
            except yaml.YAMLError:
                return None, body
            if not isinstance(data, dict):
                return None, body
            return data, body
    return None, text


def _table_cells(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    # GFM allows literal pipes inside cells when escaped as ``\|``.
    return [cell.replace("\\|", "|").strip() for cell in re.split(r"(?<!\\)\|", stripped)]


def _is_table_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped or stripped.count("|") < 2:
        return False
    return stripped.startswith("|") and stripped.endswith("|")


def _is_delimiter_row(line: str) -> bool:
    cells = _table_cells(line)
    if not cells:
        return False
    return all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def check_markdown_tables(body: str) -> list[str]:
    """Return problems for pipe-table blocks in Markdown body text.

    Fenced code blocks are ignored. A pipe block must have a GFM delimiter row
    directly after its header and every body row must keep the header width;
    otherwise markdown-it renders the block as a plain paragraph with `|`.
    """
    problems: list[str] = []
    lines = body.splitlines()
    block: list[tuple[int, str]] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    def flush() -> None:
        if not block:
            return
        start_line = block[0][0]
        if len(block) < 2 or not _is_delimiter_row(block[1][1]):
            problems.append(
                f"malformed Markdown table at body line {start_line}: missing header delimiter row"
            )
            block.clear()
            return
        header_cells = _table_cells(block[0][1])
        delimiter_cells = _table_cells(block[1][1])
        if len(header_cells) != len(delimiter_cells):
            problems.append(
                f"malformed Markdown table at body line {start_line}: "
                f"header has {len(header_cells)} columns but delimiter row has {len(delimiter_cells)}"
            )
        for line_no, row in block[2:]:
            cells = _table_cells(row)
            if len(cells) != len(header_cells):
                problems.append(
                    f"malformed Markdown table at body line {line_no}: "
                    f"row has {len(cells)} columns, expected {len(header_cells)}"
                )
        block.clear()

    for line_no, line in enumerate(lines, start=1):
        if in_fence:
            closing = re.match(rf"^\s*{re.escape(fence_char)}{{{fence_len},}}\s*$", line)
            if closing:
                in_fence = False
            continue
        fence_match = FENCE_OPEN.match(line)
        if fence_match:
            flush()
            marker = fence_match.group(1)
            in_fence = True
            fence_char = marker[0]
            fence_len = len(marker)
            continue
        if _is_table_line(line):
            block.append((line_no, line))
        else:
            flush()
    flush()
    return problems


def check_mermaid_diagrams(body: str) -> list[str]:
    """Return problems for Mermaid fences outside the build-time subset.

    Rendering happens at build time into inline SVG; validation fails early
    with a readable V5 message instead of aborting later in the renderer.
    """
    scripts_dir = pathlib.Path(__file__).resolve().parents[1] / "scripts"
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    from mermaid import MermaidError, find_mermaid_blocks, parse_flowchart

    problems: list[str] = []
    for start_line, source in find_mermaid_blocks(body):
        try:
            parse_flowchart(source)
        except MermaidError as exc:
            problems.append(f"invalid Mermaid diagram at body line {start_line}: {exc}")
    return problems


def validate(
    repo: pathlib.Path,
    cfg: dict[str, Any],
    nodes: list[dict[str, Any]],
    documents: dict[str, pathlib.Path],
    mode: str,
    report: Report,
) -> None:
    allowed = set(cfg["content"]["allowed_content_statuses"])
    publishable = set(cfg["content"]["publishable_statuses"])
    required_sections = cfg["content"]["required_module_sections"]
    placeholders = cfg["content"]["placeholders"]

    node_ids = {node["canonical_id"] for node in nodes}

    for node_id, path in sorted(documents.items()):
        relative = path.relative_to(repo).as_posix()
        text = path.read_text(encoding="utf-8")
        frontmatter, body = split_frontmatter(text)

        if frontmatter is None:
            report.error("V5-content", "missing or invalid YAML frontmatter", relative)
            continue

        for key in REQUIRED_FRONTMATTER:
            if key not in frontmatter:
                report.error("V5-content", f"frontmatter is missing '{key}'", relative)

        canonical_id = frontmatter.get("canonical_id")
        if canonical_id != node_id:
            report.error("V5-content", f"frontmatter canonical_id '{canonical_id}' does not match the file name", relative)
        if canonical_id not in node_ids:
            report.error("V5-content", "frontmatter canonical_id does not resolve to a node", relative)

        if frontmatter.get("content_type") != "module":
            report.error("V5-content", "content_type must be 'module' for track documents", relative)

        version = frontmatter.get("content_version")
        if not isinstance(version, str) or not SEMVER.match(version):
            report.error("V5-content", f"content_version '{version}' is not MAJOR.MINOR.PATCH", relative)

        for field in ("created_at", "updated_at", "last_reviewed_at"):
            value = frontmatter.get(field)
            if value is not None and not DATE.match(str(value)):
                report.error("V5-content", f"{field} must be YYYY-MM-DD", relative)

        status = frontmatter.get("content_status")
        if status not in allowed:
            report.error("V5-content", f"content_status '{status}' is not allowed", relative)
            status = None

        is_publishable = status in publishable
        review_status = frontmatter.get("review_status")
        last_reviewed = frontmatter.get("last_reviewed_at")

        if is_publishable:
            if review_status in (None, "Not Reviewed", "Pending Review"):
                report.error("V5-content", "publishable content requires a completed review_status", relative)
            if not last_reviewed:
                report.error("V5-content", "publishable content requires last_reviewed_at", relative)

        if status == "Needs Review":
            report.warning("V5-content", "content is flagged Needs Review", relative)

        for placeholder in placeholders:
            if placeholder in body:
                level_error = is_publishable
                message = f"placeholder '{placeholder}' found in content"
                if level_error:
                    report.error("V5-content", message, relative)
                else:
                    report.warning("V5-content", message, relative)

        if not re.search(r"^# .+", body, flags=re.MULTILINE):
            report.error("V5-content", "content has no H1 title", relative)

        for problem in check_markdown_tables(body):
            if is_publishable:
                report.error("V5-content", problem, relative)
            else:
                report.warning("V5-content", problem, relative)

        for problem in check_mermaid_diagrams(body):
            if is_publishable:
                report.error("V5-content", problem, relative)
            else:
                report.warning("V5-content", problem, relative)

        missing_sections = [section for section in required_sections if section not in body]
        if missing_sections:
            message = "missing required sections: " + ", ".join(missing_sections)
            if is_publishable:
                report.error("V5-content", message, relative)
            else:
                report.warning("V5-content", message, relative)

        if mode == "production" and status in ("Draft", "In Review"):
            report.info("V5-content", f"status {status} is excluded from the production build", relative)

    covered = len(documents)
    total_modules = sum(1 for node in nodes if node["node_type"] == "Module")
    if covered == total_modules:
        coverage_note = "all modules covered"
    else:
        coverage_note = "remaining modules intentionally deferred"
    report.info(
        "V5-content",
        f"module documents present: {covered}/{total_modules} ({coverage_note})",
    )