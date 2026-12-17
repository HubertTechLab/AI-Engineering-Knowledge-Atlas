"""HTML assembly for the single-file Atlas reader.

The assembled document is the only publication artifact: CSS, JavaScript,
search index and page content are inlined so the file works from `file://`
without network access.

Selection is two-pass on purpose. Pass 1 reads frontmatter only to decide
inclusion, so excluded (e.g. Draft) documents are never rendered and can never
leak their body text into a Production artifact. Pass 2 renders the included
documents with the final set of known node anchors.
"""

from __future__ import annotations

import dataclasses
import html
import json
import pathlib
import re
from typing import Any, TypedDict

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup

import sys

BUILD_DIR = pathlib.Path(__file__).resolve().parents[1]
if str(BUILD_DIR) not in sys.path:
    sys.path.insert(0, str(BUILD_DIR))

from render import RenderedDocument, insert_after_first_h1, render_document  # noqa: E402
from validators.common import load_yaml, module_document_path  # noqa: E402
from validators.content_validator import split_frontmatter  # noqa: E402

MODE_PROFILES = {
    "development": "development",
    "production": "production",
    "validation": "production",
}

# D-13: only Active nodes are eligible for the public taxonomy surface.
ELIGIBLE_STATUSES = ("Active",)

H1_PATTERN = re.compile(r"^#\s+(.+)$", re.MULTILINE)


@dataclasses.dataclass
class ContentItem:
    node: dict[str, Any]
    document: RenderedDocument


@dataclasses.dataclass
class ExcludedItem:
    node: dict[str, Any]
    title: str
    status: str


@dataclasses.dataclass
class Selection:
    included: list[ContentItem]
    excluded: list[ExcludedItem]
    without_document: list[dict[str, Any]]

    @property
    def included_ids(self) -> set[str]:
        return {item.node["canonical_id"] for item in self.included}

    @property
    def excluded_ids(self) -> set[str]:
        return {item.node["canonical_id"] for item in self.excluded}


def load_mode_profile(repo: pathlib.Path, mode: str) -> dict[str, Any]:
    profile_name = MODE_PROFILES[mode]
    return load_yaml(repo / "build" / "config" / f"{profile_name}.yaml")


def select_content(
    repo: pathlib.Path,
    cfg: dict[str, Any],
    profile: dict[str, Any],
    nodes: list[dict[str, Any]],
) -> Selection:
    include = set(profile["content"]["include_statuses"])
    exclude = set(profile["content"]["exclude_statuses"])

    candidates: list[tuple[dict[str, Any], pathlib.Path, dict[str, Any], str]] = []
    without_document: list[dict[str, Any]] = []

    for node in sorted(nodes, key=lambda item: item["display_code"]):
        if node["node_type"] not in ("Module", "Topic"):
            continue
        path = _document_path(repo, cfg, node)
        if path is None or not path.is_file():
            without_document.append(node)
            continue
        frontmatter, body = split_frontmatter(path.read_text(encoding="utf-8"))
        if frontmatter is None:
            # A malformed document is a V5 error; keep it out of the artifact.
            without_document.append(node)
            continue
        title_match = H1_PATTERN.search(body)
        title = title_match.group(1).strip() if title_match else str(frontmatter.get("canonical_id", node["canonical_id"]))
        candidates.append((node, path, frontmatter, title))

    selected = [item for item in candidates if str(item[2].get("content_status")) in include]
    selected = [item for item in selected if str(item[2].get("content_status")) not in exclude]
    excluded_items = [
        ExcludedItem(node=item[0], title=item[3], status=str(item[2].get("content_status")))
        for item in candidates
        if item not in selected
    ]

    known_ids = {item[0]["canonical_id"]: item[0]["name_zh"] for item in selected}
    included = [
        ContentItem(node=node, document=render_document(path, known_ids))
        for node, path, _frontmatter, _title in selected
    ]
    return Selection(included=included, excluded=excluded_items, without_document=without_document)


def _document_path(repo: pathlib.Path, cfg: dict[str, Any], node: dict[str, Any]) -> pathlib.Path | None:
    if node["node_type"] == "Module":
        return module_document_path(repo, cfg, node)
    if node["node_type"] == "Topic":
        pattern = cfg["content"]["topic_directory_pattern"].format(module_canonical_id=node["parent_id"])
        return repo / pattern / f"{node['canonical_id']}.md"
    return None


def _track_id(node: dict[str, Any], by_id: dict[str, dict[str, Any]]) -> str:
    current = node
    seen: set[str] = set()
    while current is not None and current["canonical_id"] not in seen:
        seen.add(current["canonical_id"])
        if current["node_type"] == "Track":
            return current["canonical_id"]
        parent_id = current.get("parent_id")
        current = by_id.get(parent_id) if parent_id else None
    return ""


def build_track_view(nodes: list[dict[str, Any]], selection: Selection) -> list[dict[str, Any]]:
    by_id = {item["canonical_id"]: item for item in nodes}
    articles_by_track: dict[str, list[ContentItem]] = {}
    for item in selection.included:
        track_id = _track_id(item.node, by_id)
        articles_by_track.setdefault(track_id, []).append(item)

    included_ids = selection.included_ids
    topics_by_module: dict[str, list[dict[str, Any]]] = {}
    for node in sorted(nodes, key=lambda item: item["display_code"]):
        if node["node_type"] == "Topic" and node.get("status") in ELIGIBLE_STATUSES:
            topics_by_module.setdefault(str(node["parent_id"]), []).append(
                {
                    "id": node["canonical_id"],
                    "code": node["display_code"],
                    "name_zh": node["name_zh"],
                    "name_en": node["name_en"],
                    "aliases": list(node.get("aliases") or []),
                    "article": node["canonical_id"] in included_ids,
                }
            )

    tracks: list[dict[str, Any]] = []
    for node in sorted(nodes, key=lambda item: item["display_code"]):
        if node["node_type"] != "Track":
            continue
        modules = sorted(
            (
                child
                for child in nodes
                if child["node_type"] == "Module"
                and child["parent_id"] == node["canonical_id"]
                and child.get("status") in ELIGIBLE_STATUSES
            ),
            key=lambda child: child["display_code"],
        )
        articles = sorted(articles_by_track.get(node["canonical_id"], []), key=lambda entry: entry.node["display_code"])
        tracks.append(
            {
                "id": node["canonical_id"],
                "code": node["display_code"],
                "name_zh": node["name_zh"],
                "name_en": node["name_en"],
                "definition": node["definition"],
                "module_count": len(modules),
                "modules": modules,
                "topics_by_module": topics_by_module,
                "article_ids": {item.node["canonical_id"] for item in articles} & included_ids,
                "articles": [{"html": Markup(render_article(item))} for item in articles],
            }
        )
    return tracks


def render_article(item: ContentItem) -> str:
    node = item.node
    document = item.document
    # Public metadata only: publication status, Display Code (D-13 / D-19 public
    # taxonomy metadata) and the published content version. Editorial fields such
    # as priority, depth_level and maturity, and the internal review date, have no
    # approved public-metadata rule and therefore stay out of the artifact.
    badges = [
        f'<li class="badge-status">{html.escape(document.content_status)}</li>',
        f"<li>{html.escape(node['display_code'])}</li>",
        f"<li>内容版本 {html.escape(document.content_version)}</li>",
    ]

    meta_bits = [node["canonical_id"], node["name_en"]]
    meta = " · ".join(html.escape(str(bit)) for bit in meta_bits)

    body = insert_after_first_h1(document.body_html, render_toc(document.toc))

    return (
        f'<article class="atlas-article" id="{html.escape(node["canonical_id"])}" '
        f'data-node-id="{html.escape(node["canonical_id"])}" '
        f'data-content-status="{html.escape(document.content_status)}">\n'
        f'<ul class="article-badges">{"".join(badges)}</ul>\n'
        f'<p class="article-meta">{meta}</p>\n'
        f'<div class="article-body">\n{body}\n</div>\n'
        f"</article>"
    )


def render_toc(toc: list[dict[str, Any]]) -> str:
    if not toc:
        return ""
    items = []
    for entry in toc:
        css = "toc-level-3" if entry["level"] >= 3 else "toc-level-2"
        items.append(f'<li class="{css}"><a href="#{entry["anchor"]}">{html.escape(entry["text"])}</a></li>')
    return f'<details class="toc" open><summary>本页目录</summary><ol>{"".join(items)}</ol></details>'


def build_navigation(tracks: list[dict[str, Any]]) -> str:
    lines = ["<ul>"]
    for track in tracks:
        has_content = bool(track["articles"])
        lines.append(f'  <li class="nav-track" data-track-id="{track["id"]}">')
        lines.append(f"    <details{' open' if has_content else ''}>")
        lines.append(
            f'      <summary><span class="nav-code">{html.escape(track["code"])}</span>'
            f'{html.escape(track["name_zh"])}</summary>'
        )
        lines.append('      <ul class="nav-modules">')
        for node in track["modules"]:
            label = f'<span class="nav-code">{html.escape(node["display_code"])}</span>{html.escape(node["name_zh"])}'
            topics = track.get("topics_by_module", {}).get(node["canonical_id"], [])
            if node["canonical_id"] in track["article_ids"]:
                opening = f'        <li><a href="#{node["canonical_id"]}" data-node-id="{node["canonical_id"]}">{label}</a>'
            else:
                opening = f'        <li><span class="nav-missing" title="尚无正文">{label}</span>'
            if not topics:
                lines.append(opening + "</li>")
                continue
            lines.append(opening)
            lines.append('          <ul class="nav-topics">')
            for topic in topics:
                topic_label = f'<span class="nav-code">{html.escape(topic["code"])}</span>{html.escape(topic["name_zh"])}'
                if topic["article"]:
                    lines.append(
                        f'            <li><a href="#{topic["id"]}" data-node-id="{topic["id"]}">{topic_label}</a></li>'
                    )
                else:
                    lines.append(
                        f'            <li><span class="nav-missing" title="尚无正文">{topic_label}</span></li>'
                    )
            lines.append("          </ul>")
            lines.append("        </li>")
        lines.append("      </ul>")
        lines.append("    </details>")
        lines.append("  </li>")
    lines.append("</ul>")
    return "\n".join(lines)


class SearchEntry(TypedDict):
    """Search index entry.

    `text` is content-only: only published document bodies may fill it.
    `summary` is taxonomy-only: public classification description such as a
    Track definition. Keeping them apart is what stops taxonomy wording from
    being mistaken for published prose.
    """

    id: str
    type: str
    layer: str
    content_state: str
    navigable: bool
    title: str
    title_en: str
    code: str
    aliases: list[str]
    summary: str
    text: str
    keywords: list[str]
    order: int


def build_search_entries(tracks: list[dict[str, Any]], selection: Selection) -> list[dict[str, Any]]:
    """Build the search index with two explicit layers (D-14).

    - `layer: taxonomy`  : public taxonomy metadata only (names, English names,
                           aliases, display code, summary). Never carries body
                           text.
    - `layer: content`   : published document title and rendered body text.

    A node without published content still appears, but only as a taxonomy
    entry: `content_state: "unpublished"`, `navigable: false`, empty `text`.
    This keeps the public map searchable without exposing unpublished prose.
    """
    included = {item.node["canonical_id"]: item for item in selection.included}
    entries: list[dict[str, Any]] = []
    order = 0

    for track in tracks:
        order += 1
        entries.append(
            {
                "id": f'track-{track["code"]}',
                "type": "Track",
                "layer": "taxonomy",
                "content_state": "not_applicable",
                "navigable": True,
                "title": track["name_zh"],
                "title_en": track["name_en"],
                "code": track["code"],
                "aliases": [],
                "summary": track["definition"],
                "text": "",
                "keywords": [track["name_zh"], track["name_en"], track["code"]],
                "order": order,
            }
        )

        for node in track["modules"]:
            order += 1
            node_id = node["canonical_id"]
            aliases = list(node.get("aliases") or [])
            base = {
                "id": node_id,
                "type": node["node_type"],
                "title": node["name_zh"],
                "title_en": node["name_en"],
                "code": node["display_code"],
                "aliases": aliases,
                "summary": "",
                "order": order,
            }
            item = included.get(node_id)
            if item is not None:
                entries.append(
                    {
                        **base,
                        "layer": "content",
                        "content_state": "published",
                        "navigable": True,
                        "text": item.document.plain_text[:4000],
                        "keywords": list(
                            dict.fromkeys(
                                [
                                    node["name_zh"],
                                    node["name_en"],
                                    *aliases,
                                    node["display_code"],
                                    *node.get("keywords", []),
                                    *node.get("scope", []),
                                ]
                            )
                        ),
                    }
                )
            else:
                entries.append(
                    {
                        **base,
                        "layer": "taxonomy",
                        "content_state": "unpublished",
                        "navigable": False,
                        "text": "",
                        "keywords": list(
                            dict.fromkeys(
                                [
                                    node["name_zh"],
                                    node["name_en"],
                                    *aliases,
                                    node["display_code"],
                                ]
                            )
                        ),
                    }
                )

            # Topics are searchable as their own entries so that a Topic with a
            # document is reachable, and a Topic without one still shows up as
            # public taxonomy metadata (D-14).
            for topic in track.get("topics_by_module", {}).get(node_id, []):
                order += 1
                topic_item = included.get(topic["id"])
                topic_base = {
                    "id": topic["id"],
                    "type": "Topic",
                    "title": topic["name_zh"],
                    "title_en": topic["name_en"],
                    "code": topic["code"],
                    "aliases": topic["aliases"],
                    "order": order,
                }
                if topic_item is not None:
                    entries.append(
                        {
                            **topic_base,
                            "layer": "content",
                            "content_state": "published",
                            "navigable": True,
                            "summary": "",
                            "text": topic_item.document.plain_text[:4000],
                            "keywords": list(
                                dict.fromkeys(
                                    [
                                        topic["name_zh"],
                                        topic["name_en"],
                                        *topic["aliases"],
                                        topic["code"],
                                    ]
                                )
                            ),
                        }
                    )
                else:
                    entries.append(
                        {
                            **topic_base,
                            "layer": "taxonomy",
                            "content_state": "unpublished",
                            "navigable": False,
                            "summary": "",
                            "text": "",
                            "keywords": list(
                                dict.fromkeys(
                                    [
                                        topic["name_zh"],
                                        topic["name_en"],
                                        *topic["aliases"],
                                        topic["code"],
                                    ]
                                )
                            ),
                        }
                    )
    return entries


def serialize_search_index(entries: list[dict[str, Any]]) -> str:
    payload = json.dumps(entries, ensure_ascii=False, separators=(",", ":"))
    return payload.replace("</", "<\\/")


def create_environment() -> Environment:
    return Environment(
        loader=FileSystemLoader(str(BUILD_DIR / "templates")),
        autoescape=select_autoescape(enabled_extensions=("html", "j2")),
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
    )


def render_page(
    atlas: dict[str, Any],
    counts: dict[str, int],
    tracks: list[dict[str, Any]],
    nav_html: str,
    search_entries: list[dict[str, Any]],
    notice: str,
) -> str:
    template = create_environment().get_template("index.html.j2")
    css = (BUILD_DIR / "assets" / "css" / "atlas.css").read_text(encoding="utf-8")
    js = (BUILD_DIR / "assets" / "js" / "atlas.js").read_text(encoding="utf-8")
    return template.render(
        atlas=atlas,
        counts=counts,
        tracks=tracks,
        nav_html=Markup(nav_html),
        search_json=Markup(serialize_search_index(search_entries)),
        css=Markup(css),
        js=Markup(js),
        notice=notice,
    )


def counts_for(nodes: list[dict[str, Any]], selection: Selection) -> dict[str, int]:
    return {
        "tracks": sum(1 for node in nodes if node["node_type"] == "Track"),
        "modules_total": sum(1 for node in nodes if node["node_type"] == "Module"),
        "modules_with_content": sum(1 for item in selection.included if item.node["node_type"] == "Module"),
    }