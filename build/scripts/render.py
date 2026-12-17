"""Markdown rendering for the Atlas build pipeline.

Design notes:
- Canonical IDs are the only identity mechanism. A bare `KA-N-000030` in body
  text becomes a link to the node anchor when that node is part of the build;
  otherwise it stays visible but unlinked, so no dead anchor is produced.
- Frontmatter parsing is reused from the V5 content validator so the build and
  the validator can never disagree about where frontmatter ends.
- Section anchors are namespaced by Canonical ID (`sec-<Canonical ID>-<n>`)
  so every heading id is globally unique in the single-file artifact while
  remaining deterministic and ASCII-safe; node anchors keep the Canonical ID.
- Markdown tables are wrapped in a scrollable container so wide tables stay
  readable on narrow viewports without changing table semantics.
- Mermaid flowchart fences are rendered at build time into deterministic inline
  SVG, keeping the single-file artifact offline while GitHub still renders the
  original ```mermaid source directly.
"""

from __future__ import annotations

import dataclasses
import pathlib
import re
import sys
from typing import Any

from markdown_it import MarkdownIt
from markdown_it.common.utils import escapeHtml

BUILD_DIR = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
for _entry in (str(BUILD_DIR), str(SCRIPTS_DIR)):
    if _entry not in sys.path:
        sys.path.insert(0, _entry)

from mermaid import MermaidError, render_mermaid_figure  # noqa: E402
from validators.content_validator import split_frontmatter  # noqa: E402

NODE_REF_PATTERN = re.compile(r"KA-N-[0-9]{6}")
H1_PATTERN = re.compile(r"^#\s+(.+)$", re.MULTILINE)
TAG_PATTERN = re.compile(r"<[^>]+>")


@dataclasses.dataclass
class RenderedDocument:
    node_id: str
    frontmatter: dict[str, Any]
    body_html: str
    toc: list[dict[str, Any]]
    plain_text: str
    title: str

    @property
    def content_status(self) -> str:
        return str(self.frontmatter.get("content_status", ""))

    @property
    def content_version(self) -> str:
        return str(self.frontmatter.get("content_version", ""))


def create_markdown(known_ids: dict[str, str]) -> MarkdownIt:
    """Create a Markdown renderer that links known Canonical IDs."""
    md = MarkdownIt("commonmark", {"html": False, "breaks": False, "typographer": False})
    md.enable(["table", "strikethrough"])

    def render_text(self, tokens, idx, options, env):  # noqa: ANN001 - markdown-it signature
        content = tokens[idx].content
        if not content:
            return ""
        if not NODE_REF_PATTERN.search(content):
            return escapeHtml(content)

        parts: list[str] = []
        cursor = 0
        for match in NODE_REF_PATTERN.finditer(content):
            node_id = match.group(0)
            parts.append(escapeHtml(content[cursor : match.start()]))
            if node_id in known_ids:
                title = escapeHtml(known_ids[node_id])
                parts.append(
                    f'<a class="node-ref" href="#{node_id}" data-node-ref="{node_id}" title="{title}">{node_id}</a>'
                )
            else:
                parts.append(f'<span class="node-missing" data-missing-node="{node_id}">{node_id}</span>')
            cursor = match.end()
        parts.append(escapeHtml(content[cursor:]))
        return "".join(parts)

    md.add_render_rule("text", render_text)

    def render_table_open(self, tokens, idx, options, env):  # noqa: ANN001 - markdown-it signature
        return '<div class="table-wrap">\n<table>\n'

    def render_table_close(self, tokens, idx, options, env):  # noqa: ANN001 - markdown-it signature
        return "</table>\n</div>\n"

    md.add_render_rule("table_open", render_table_open)
    md.add_render_rule("table_close", render_table_close)

    default_fence = md.renderer.rules["fence"]

    def render_fence(self, tokens, idx, options, env):  # noqa: ANN001 - markdown-it signature
        token = tokens[idx]
        info = (token.info or "").strip().split(maxsplit=1)[0].lower() if token.info else ""
        if info == "mermaid":
            try:
                return render_mermaid_figure(token.content)
            except MermaidError as exc:
                line = getattr(token, "map", None)
                location = f" (near Markdown line {line[0] + 1})" if line else ""
                raise ValueError(f"invalid Mermaid diagram{location}: {exc}") from exc
        return default_fence(tokens, idx, options, env)

    md.add_render_rule("fence", render_fence)
    return md


def render_document(
    path: pathlib.Path,
    known_ids: dict[str, str],
) -> RenderedDocument:
    text = path.read_text(encoding="utf-8")
    frontmatter, body = split_frontmatter(text)
    if frontmatter is None:
        raise ValueError(f"{path}: missing or invalid frontmatter")

    node_id = str(frontmatter.get("canonical_id", path.stem))
    md = create_markdown(known_ids)
    tokens = md.parse(body)
    env: dict[str, Any] = {"atlas_known_ids": known_ids}
    toc: list[dict[str, Any]] = []
    section_index = 0

    for index, token in enumerate(tokens):
        if token.type != "heading_open" or token.tag not in ("h1", "h2", "h3"):
            continue
        inline = tokens[index + 1] if index + 1 < len(tokens) else None
        heading_text = inline.content.strip() if inline is not None else ""
        if token.tag == "h1":
            continue
        section_index += 1
        anchor = f"sec-{node_id}-{section_index}"
        token.attrSet("id", anchor)
        toc.append(
            {
                "level": int(token.tag[1]),
                "text": heading_text,
                "anchor": anchor,
            }
        )

    body_html = md.renderer.render(tokens, md.options, env)
    title_match = H1_PATTERN.search(body)
    title = title_match.group(1).strip() if title_match else path.stem

    return RenderedDocument(
        node_id=node_id,
        frontmatter=frontmatter,
        body_html=body_html,
        toc=toc,
        plain_text=html_to_text(body_html),
        title=title,
    )


def html_to_text(html: str) -> str:
    """Flatten HTML into plain text for the search index."""
    import html as html_module

    without_tags = TAG_PATTERN.sub(" ", html)
    unescaped = html_module.unescape(without_tags)
    collapsed = re.sub(r"\s+", " ", unescaped).strip()
    return collapsed


def insert_after_first_h1(body_html: str, fragment: str) -> str:
    """Insert a fragment after the first closing </h1>, else prepend it."""
    marker = "</h1>"
    position = body_html.find(marker)
    if position == -1:
        return fragment + body_html
    cut = position + len(marker)
    return body_html[:cut] + "\n" + fragment + body_html[cut:]