"""Build-time Mermaid flowchart renderer.

The standalone Atlas HTML is a single offline file with no external runtime
dependencies. Mermaid syntax in Markdown fences is therefore parsed and
rendered into static inline SVG during the build instead of being shipped as
raw source or loaded from a CDN.

Supported subset (validated strictly; unsupported syntax raises MermaidError):
- ``flowchart LR|TD|TB`` / ``graph LR|TD|TB``
- node shapes: ``[rect]``, ``(rounded)``, ``([stadium])``, ``((circle))``,
  ``{diamond}`` and ``[(cylinder)]``
- directed edges ``-->`` and dotted/thick arrows ``-.->`` / ``==>`` with
  optional ``|label|``; edge chains on one line are supported
- blank lines and ``%%`` comments

The renderer is deterministic: node order, layering and coordinates depend
only on the source text. It emits no ``id`` attributes, no scripts and no
external references.
"""

from __future__ import annotations

import dataclasses
import html
import re
from collections import OrderedDict, deque
from unicodedata import east_asian_width


class MermaidError(ValueError):
    """Raised when a Mermaid fence cannot be parsed by the supported subset."""


@dataclasses.dataclass
class MermaidNode:
    id: str
    label: str
    shape: str = "rect"


@dataclasses.dataclass
class MermaidEdge:
    source: str
    target: str
    label: str = ""
    style: str = "solid"


@dataclasses.dataclass
class MermaidGraph:
    direction: str
    nodes: "OrderedDict[str, MermaidNode]"
    edges: list[MermaidEdge]


NODE_ID_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
DIRECTIVE_RE = re.compile(r"^(?:flowchart|graph)\s+(LR|RL|TD|TB|BT)\s*;?$")
EDGE_TOKEN_RE = re.compile(r"(-->|-\.->|==>)\s*")
SHAPE_OPENERS = (
    ("((", "))", "circle"),
    ("([", "])", "stadium"),
    ("[(", ")]", "cylinder"),
    ("[", "]", "rect"),
    ("{", "}", "diamond"),
    ("(", ")", "rounded"),
)


def _parse_node_reference(
    text: str,
    position: int,
    nodes: "OrderedDict[str, MermaidNode]",
    line_no: int,
) -> tuple[str, int]:
    while position < len(text) and text[position].isspace():
        position += 1
    match = NODE_ID_RE.match(text, position)
    if not match:
        raise MermaidError(f"line {line_no}: expected a node id near {text[position:position + 20]!r}")
    node_id = match.group(0)
    position = match.end()

    shape = "rect"
    label = node_id
    explicit = False
    for opener, closer, candidate_shape in SHAPE_OPENERS:
        if text.startswith(opener, position):
            end = text.find(closer, position + len(opener))
            if end == -1:
                raise MermaidError(
                    f"line {line_no}: node {node_id} is missing closing {closer!r}"
                )
            raw_label = text[position + len(opener) : end].strip()
            if len(raw_label) >= 2 and raw_label[0] == raw_label[-1] and raw_label[0] in ('"', "'"):
                raw_label = raw_label[1:-1]
            if not raw_label:
                raise MermaidError(f"line {line_no}: node {node_id} has an empty label")
            shape = candidate_shape
            label = raw_label
            explicit = True
            position = end + len(closer)
            break

    existing = nodes.get(node_id)
    if existing is None:
        nodes[node_id] = MermaidNode(id=node_id, label=label, shape=shape)
    elif explicit:
        existing.label = label
        existing.shape = shape
    return node_id, position


def parse_flowchart(source: str) -> MermaidGraph:
    """Parse the supported Mermaid flowchart subset into a graph."""
    lines = source.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    direction: str | None = None
    nodes: "OrderedDict[str, MermaidNode]" = OrderedDict()
    edges: list[MermaidEdge] = []

    for line_no, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line or line.startswith("%%"):
            continue
        if direction is None:
            if not line.startswith(("flowchart", "graph")):
                raise MermaidError(
                    f"line {line_no}: expected a 'flowchart LR|TD' or 'graph LR|TD' header"
                )
            match = DIRECTIVE_RE.match(line)
            if not match:
                raise MermaidError(f"line {line_no}: unsupported diagram header {line!r}")
            direction = match.group(1)
            if direction in ("RL", "BT"):
                raise MermaidError(
                    f"line {line_no}: direction {direction} is not supported by the build-time renderer"
                )
            continue

        position = 0
        current_id, position = _parse_node_reference(line, position, nodes, line_no)
        while True:
            while position < len(line) and (line[position].isspace() or line[position] == ";"):
                position += 1
            if position >= len(line):
                break
            edge_match = EDGE_TOKEN_RE.match(line, position)
            if not edge_match:
                raise MermaidError(
                    f"line {line_no}: unsupported syntax near {line[position:position + 24]!r}"
                )
            token = edge_match.group(1)
            style = "dotted" if token == "-.->" else ("thick" if token == "==>" else "solid")
            position = edge_match.end()
            edge_label = ""
            if position < len(line) and line[position] == "|":
                label_end = line.find("|", position + 1)
                if label_end == -1:
                    raise MermaidError(f"line {line_no}: edge label is missing closing '|'")
                edge_label = line[position + 1 : label_end].strip()
                position = label_end + 1
            target_id, position = _parse_node_reference(line, position, nodes, line_no)
            edges.append(
                MermaidEdge(source=current_id, target=target_id, label=edge_label, style=style)
            )
            current_id = target_id

    if direction is None:
        raise MermaidError("missing flowchart header (expected 'flowchart LR' or 'flowchart TD')")
    if not nodes:
        raise MermaidError("diagram contains no nodes")
    return MermaidGraph(direction=direction, nodes=nodes, edges=edges)


def _display_width(text: str) -> int:
    width = 0
    for char in text:
        width += 2 if east_asian_width(char) in ("W", "F") else 1
    return width


def _node_size(node: MermaidNode) -> tuple[float, float]:
    text_width = _display_width(node.label) * 7.2
    if node.shape == "diamond":
        return max(118.0, text_width + 58.0), 64.0
    if node.shape == "cylinder":
        return max(96.0, text_width + 34.0), 48.0
    if node.shape == "circle":
        diameter = max(62.0, text_width + 24.0)
        return diameter, diameter
    if node.shape == "stadium":
        return max(96.0, text_width + 36.0), 44.0
    return max(90.0, text_width + 28.0), 42.0


@dataclasses.dataclass
class _Geom:
    node: MermaidNode
    x: float
    y: float
    width: float
    height: float
    rank: int


def _fmt(value: float) -> str:
    rounded = round(value, 1)
    if rounded == int(rounded):
        return str(int(rounded))
    return f"{rounded:.1f}"


def _arrowhead_points(tip_x: float, tip_y: float, direction: tuple[int, int]) -> str:
    dx, dy = direction
    length = 8.5
    half = 4.5
    base_x = tip_x - dx * length
    base_y = tip_y - dy * length
    if dx:
        points = [(tip_x, tip_y), (base_x, base_y - half), (base_x, base_y + half)]
    else:
        points = [(tip_x, tip_y), (base_x - half, base_y), (base_x + half, base_y)]
    return " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in points)


def _render_node(geom: _Geom) -> str:
    node = geom.node
    left = geom.x - geom.width / 2
    top = geom.y - geom.height / 2
    right = geom.x + geom.width / 2
    bottom = geom.y + geom.height / 2
    label = html.escape(node.label)

    if node.shape == "diamond":
        points = [
            (geom.x, top),
            (right, geom.y),
            (geom.x, bottom),
            (left, geom.y),
        ]
        point_text = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in points)
        shape = f'<polygon class="mermaid-node-shape" points="{point_text}"/>'
    elif node.shape == "circle":
        shape = (
            f'<circle class="mermaid-node-shape" cx="{_fmt(geom.x)}" cy="{_fmt(geom.y)}" '
            f'r="{_fmt(geom.width / 2)}"/>'
        )
    elif node.shape == "cylinder":
        radius_y = 7.0
        shape = (
            f'<path class="mermaid-node-shape" d="M {_fmt(left)} {_fmt(top + radius_y)} '
            f'A {_fmt(geom.width / 2)} {_fmt(radius_y)} 0 0 1 {_fmt(right)} {_fmt(top + radius_y)} '
            f'L {_fmt(right)} {_fmt(bottom - radius_y)} '
            f'A {_fmt(geom.width / 2)} {_fmt(radius_y)} 0 0 1 {_fmt(left)} {_fmt(bottom - radius_y)} Z"/>'
            f'<ellipse class="mermaid-node-cap" cx="{_fmt(geom.x)}" cy="{_fmt(top + radius_y)}" '
            f'rx="{_fmt(geom.width / 2)}" ry="{_fmt(radius_y)}"/>'
        )
    else:
        radius = 18 if node.shape == "rounded" else (22 if node.shape == "stadium" else 6)
        shape = (
            f'<rect class="mermaid-node-shape" x="{_fmt(left)}" y="{_fmt(top)}" '
            f'width="{_fmt(geom.width)}" height="{_fmt(geom.height)}" rx="{radius}"/>'
        )

    return (
        f'<g class="mermaid-node" data-mermaid-node="{html.escape(node.id)}">'
        f"{shape}"
        f'<text class="mermaid-node-label" x="{_fmt(geom.x)}" y="{_fmt(geom.y)}">{label}</text>'
        f"</g>"
    )


def _edge_curve(
    source_geom: _Geom,
    target_geom: _Geom,
    direction: str,
) -> tuple[str, tuple[int, int], tuple[float, float]]:
    """Return (path d, arrowhead direction, label anchor) for a forward edge."""
    if direction == "LR":
        x1 = source_geom.x + source_geom.width / 2
        y1 = source_geom.y
        x2 = target_geom.x - target_geom.width / 2
        y2 = target_geom.y
        bend = max(26.0, abs(x2 - x1) * 0.42)
        path = (
            f"M {_fmt(x1)} {_fmt(y1)} "
            f"C {_fmt(x1 + bend)} {_fmt(y1)}, {_fmt(x2 - bend)} {_fmt(y2)}, {_fmt(x2)} {_fmt(y2)}"
        )
        return path, (1, 0), ((x1 + x2) / 2, (y1 + y2) / 2)
    x1 = source_geom.x
    y1 = source_geom.y + source_geom.height / 2
    x2 = target_geom.x
    y2 = target_geom.y - target_geom.height / 2
    bend = max(26.0, abs(y2 - y1) * 0.42)
    path = (
        f"M {_fmt(x1)} {_fmt(y1)} "
        f"C {_fmt(x1)} {_fmt(y1 + bend)}, {_fmt(x2)} {_fmt(y2 - bend)}, {_fmt(x2)} {_fmt(y2)}"
    )
    return path, (0, 1), ((x1 + x2) / 2, (y1 + y2) / 2)


def _loop_route(
    source_geom: _Geom,
    target_geom: _Geom,
    direction: str,
    loop_offset: float,
    node_bounds: tuple[float, float, float, float],
) -> tuple[str, tuple[int, int], tuple[float, float], tuple[float, float]]:
    """Route a back/same-rank edge around the bottom (LR) or right (TD)."""
    min_x, min_y, max_x, max_y = node_bounds
    if direction == "LR":
        x1 = source_geom.x
        y1 = source_geom.y + source_geom.height / 2
        x2 = target_geom.x
        y2 = target_geom.y + target_geom.height / 2
        loop_y = max_y + 24.0 + loop_offset
        path = (
            f"M {_fmt(x1)} {_fmt(y1)} L {_fmt(x1)} {_fmt(loop_y)} "
            f"L {_fmt(x2)} {_fmt(loop_y)} L {_fmt(x2)} {_fmt(y2)}"
        )
        return path, (0, -1), ((x1 + x2) / 2, loop_y), (x2, y2)
    x1 = source_geom.x + source_geom.width / 2
    y1 = source_geom.y
    x2 = target_geom.x + target_geom.width / 2
    y2 = target_geom.y
    loop_x = max_x + 24.0 + loop_offset
    path = (
        f"M {_fmt(x1)} {_fmt(y1)} L {_fmt(loop_x)} {_fmt(y1)} "
        f"L {_fmt(loop_x)} {_fmt(y2)} L {_fmt(x2)} {_fmt(y2)}"
    )
    return path, (-1, 0), (loop_x, (y1 + y2) / 2), (x2, y2)


def _skip_route(
    source_geom: _Geom,
    target_geom: _Geom,
    direction: str,
    side: str,
    offset: float,
    node_bounds: tuple[float, float, float, float],
) -> tuple[str, tuple[int, int], tuple[float, float], tuple[float, float]]:
    """Route an edge that skips layers around the top/bottom (LR) or side (TD)."""
    min_x, min_y, max_x, max_y = node_bounds
    if direction == "LR":
        x1 = source_geom.x
        x2 = target_geom.x
        if side == "top":
            y1 = source_geom.y - source_geom.height / 2
            y2 = target_geom.y - target_geom.height / 2
            lane_y = min_y - 24.0 - offset
            path = (
                f"M {_fmt(x1)} {_fmt(y1)} L {_fmt(x1)} {_fmt(lane_y)} "
                f"L {_fmt(x2)} {_fmt(lane_y)} L {_fmt(x2)} {_fmt(y2)}"
            )
            return path, (0, 1), ((x1 + x2) / 2, lane_y), (x2, y2)
        y1 = source_geom.y + source_geom.height / 2
        y2 = target_geom.y + target_geom.height / 2
        lane_y = max_y + 24.0 + offset
        path = (
            f"M {_fmt(x1)} {_fmt(y1)} L {_fmt(x1)} {_fmt(lane_y)} "
            f"L {_fmt(x2)} {_fmt(lane_y)} L {_fmt(x2)} {_fmt(y2)}"
        )
        return path, (0, -1), ((x1 + x2) / 2, lane_y), (x2, y2)
    y1 = source_geom.y
    y2 = target_geom.y
    if side == "left":
        x1 = source_geom.x - source_geom.width / 2
        x2 = target_geom.x - target_geom.width / 2
        lane_x = min_x - 24.0 - offset
        path = (
            f"M {_fmt(x1)} {_fmt(y1)} L {_fmt(lane_x)} {_fmt(y1)} "
            f"L {_fmt(lane_x)} {_fmt(y2)} L {_fmt(x2)} {_fmt(y2)}"
        )
        return path, (1, 0), (lane_x, (y1 + y2) / 2), (x2, y2)
    x1 = source_geom.x + source_geom.width / 2
    x2 = target_geom.x + target_geom.width / 2
    lane_x = max_x + 24.0 + offset
    path = (
        f"M {_fmt(x1)} {_fmt(y1)} L {_fmt(lane_x)} {_fmt(y1)} "
        f"L {_fmt(lane_x)} {_fmt(y2)} L {_fmt(x2)} {_fmt(y2)}"
    )
    return path, (-1, 0), (lane_x, (y1 + y2) / 2), (x2, y2)


def _route_bounds_update(
    kind: str,
    side: str,
    offset: float,
    node_bounds: tuple[float, float, float, float],
    direction: str,
) -> tuple[float, float, float, float]:
    min_x, min_y, max_x, max_y = node_bounds
    if kind == "loop":
        if direction == "LR":
            return (min_x, min_y, max_x, max(max_y, max_y + 24.0 + offset + 14.0))
        return (min_x, min_y, max(max_x, max_x + 24.0 + offset + 14.0), max_y)
    if kind == "skip":
        if direction == "LR":
            if side == "top":
                return (min_x, min(min_y, min_y - 24.0 - offset - 14.0), max_x, max_y)
            return (min_x, min_y, max_x, max(max_y, max_y + 24.0 + offset + 14.0))
        if side == "left":
            return (min(min_x, min_x - 24.0 - offset - 14.0), min_y, max_x, max_y)
        return (min_x, min_y, max(max_x, max_x + 24.0 + offset + 14.0), max_y)
    return node_bounds


def _build_layout(
    graph: MermaidGraph,
) -> tuple[
    dict[str, _Geom],
    list[tuple[str, str, float]],
    tuple[float, float, float, float],
]:
    node_order = {node_id: index for index, node_id in enumerate(graph.nodes)}
    outgoing: dict[str, list[int]] = {node_id: [] for node_id in graph.nodes}
    for edge_index, edge in enumerate(graph.edges):
        outgoing[edge.source].append(edge_index)

    state: dict[str, int] = {}
    back_edges: set[int] = set()

    def visit(node_id: str) -> None:
        state[node_id] = 1
        for edge_index in outgoing[node_id]:
            target = graph.edges[edge_index].target
            target_state = state.get(target, 0)
            if target_state == 0:
                visit(target)
            elif target_state == 1:
                back_edges.add(edge_index)
        state[node_id] = 2

    for node_id in graph.nodes:
        if state.get(node_id, 0) == 0:
            visit(node_id)

    indegree = {node_id: 0 for node_id in graph.nodes}
    for edge_index, edge in enumerate(graph.edges):
        if edge_index not in back_edges:
            indegree[edge.target] += 1
    rank = {node_id: 0 for node_id in graph.nodes}
    queue = deque(node_id for node_id in graph.nodes if indegree[node_id] == 0)
    while queue:
        source = queue.popleft()
        for edge_index in outgoing[source]:
            if edge_index in back_edges:
                continue
            target = graph.edges[edge_index].target
            rank[target] = max(rank[target], rank[source] + 1)
            indegree[target] -= 1
            if indegree[target] == 0:
                queue.append(target)

    layer_count = max(rank.values()) + 1
    layers: list[list[str]] = [[] for _ in range(layer_count)]
    for node_id in graph.nodes:
        layers[rank[node_id]].append(node_id)

    # One barycenter pass reduces obvious crossings while remaining deterministic.
    for layer_index in range(1, layer_count):
        previous = {node_id: index for index, node_id in enumerate(layers[layer_index - 1])}
        predecessors: dict[str, list[str]] = {node_id: [] for node_id in layers[layer_index]}
        for edge_index, edge in enumerate(graph.edges):
            if edge_index in back_edges:
                continue
            if edge.target in predecessors:
                predecessors[edge.target].append(edge.source)

        def sort_key(node_id: str) -> tuple[float, int]:
            preds = [p for p in predecessors[node_id] if p in previous]
            if preds:
                return (sum(previous[p] for p in preds) / len(preds), node_order[node_id])
            return (float(node_order[node_id]), node_order[node_id])

        layers[layer_index].sort(key=sort_key)

    sizes = {node_id: _node_size(node) for node_id, node in graph.nodes.items()}
    geoms: dict[str, _Geom] = {}

    if graph.direction == "LR":
        inline_label_width = max(
            (
                _display_width(edge.label) * 6.6 + 12.0
                for edge_index, edge in enumerate(graph.edges)
                if edge.label
                and edge_index not in back_edges
                and rank[edge.target] - rank[edge.source] == 1
            ),
            default=0.0,
        )
        gap_x = max(64.0, inline_label_width + 18.0)
        gap_y = 28.0
        column_widths = [
            max(sizes[node_id][0] for node_id in layer) for layer in layers
        ]
        cursor_x = 0.0
        for layer_index, layer in enumerate(layers):
            center_x = cursor_x + column_widths[layer_index] / 2
            heights = [sizes[node_id][1] for node_id in layer]
            total_height = sum(heights) + gap_y * (len(layer) - 1)
            cursor_y = -total_height / 2
            for node_id in layer:
                width, height = sizes[node_id]
                geoms[node_id] = _Geom(
                    node=graph.nodes[node_id],
                    x=center_x,
                    y=cursor_y + height / 2,
                    width=width,
                    height=height,
                    rank=rank[node_id],
                )
                cursor_y += height + gap_y
            cursor_x += column_widths[layer_index] + gap_x
    else:
        gap_x = 32.0
        gap_y = 62.0
        row_heights = [
            max(sizes[node_id][1] for node_id in layer) for layer in layers
        ]
        cursor_y = 0.0
        for layer_index, layer in enumerate(layers):
            center_y = cursor_y + row_heights[layer_index] / 2
            widths = [sizes[node_id][0] for node_id in layer]
            total_width = sum(widths) + gap_x * (len(layer) - 1)
            cursor_x = -total_width / 2
            for node_id in layer:
                width, height = sizes[node_id]
                geoms[node_id] = _Geom(
                    node=graph.nodes[node_id],
                    x=cursor_x + width / 2,
                    y=center_y,
                    width=width,
                    height=height,
                    rank=rank[node_id],
                )
                cursor_x += width + gap_x
            cursor_y += row_heights[layer_index] + gap_y

    min_x = min(geom.x - geom.width / 2 for geom in geoms.values())
    max_x = max(geom.x + geom.width / 2 for geom in geoms.values())
    min_y = min(geom.y - geom.height / 2 for geom in geoms.values())
    max_y = max(geom.y + geom.height / 2 for geom in geoms.values())
    node_bounds = (min_x, min_y, max_x, max_y)
    bounds = node_bounds

    mid_y = (min_y + max_y) / 2
    mid_x = (min_x + max_x) / 2
    routes: list[tuple[str, str, float]] = []
    loop_counter = 0
    skip_counters = {"top": 0, "bottom": 0, "left": 0, "right": 0}
    for edge_index, edge in enumerate(graph.edges):
        source_geom = geoms[edge.source]
        target_geom = geoms[edge.target]
        if edge_index in back_edges or rank[edge.target] <= rank[edge.source]:
            side = "bottom" if graph.direction == "LR" else "right"
            route = ("loop", side, 26.0 * loop_counter)
            loop_counter += 1
        elif rank[edge.target] - rank[edge.source] > 1:
            if graph.direction == "LR":
                side = "top" if (source_geom.y + target_geom.y) / 2 <= mid_y else "bottom"
            else:
                side = "left" if (source_geom.x + target_geom.x) / 2 <= mid_x else "right"
            route = ("skip", side, 26.0 * skip_counters[side])
            skip_counters[side] += 1
        else:
            route = ("direct", "", 0.0)
        routes.append(route)
        route_bounds = _route_bounds_update(
            route[0], route[1], route[2], node_bounds, graph.direction
        )
        bounds = (
            min(bounds[0], route_bounds[0]),
            min(bounds[1], route_bounds[1]),
            max(bounds[2], route_bounds[2]),
            max(bounds[3], route_bounds[3]),
        )
    return geoms, routes, bounds


def render_flowchart_svg(source: str) -> str:
    """Render a Mermaid flowchart fence as a deterministic inline SVG."""
    return _render_svg_from_graph(parse_flowchart(source))


def _render_svg_from_graph(graph: MermaidGraph) -> str:
    geoms, routes, bounds = _build_layout(graph)
    node_min_x = min(geom.x - geom.width / 2 for geom in geoms.values())
    node_max_x = max(geom.x + geom.width / 2 for geom in geoms.values())
    node_min_y = min(geom.y - geom.height / 2 for geom in geoms.values())
    node_max_y = max(geom.y + geom.height / 2 for geom in geoms.values())
    node_bounds = (node_min_x, node_min_y, node_max_x, node_max_y)

    edge_parts: list[str] = []
    label_parts: list[str] = []
    for edge, (kind, side, offset) in zip(graph.edges, routes):
        source_geom = geoms[edge.source]
        target_geom = geoms[edge.target]
        if kind == "loop":
            path, arrow_direction, label_anchor, tip = _loop_route(
                source_geom,
                target_geom,
                graph.direction,
                offset,
                node_bounds,
            )
            tip_x, tip_y = tip
        elif kind == "skip":
            path, arrow_direction, label_anchor, tip = _skip_route(
                source_geom,
                target_geom,
                graph.direction,
                side,
                offset,
                node_bounds,
            )
            tip_x, tip_y = tip
        else:
            path, arrow_direction, label_anchor = _edge_curve(
                source_geom, target_geom, graph.direction
            )
            # The cubic endpoint sits on the target boundary.
            tip_x = (
                target_geom.x - target_geom.width / 2
                if graph.direction == "LR"
                else target_geom.x
            )
            tip_y = (
                target_geom.y
                if graph.direction == "LR"
                else target_geom.y - target_geom.height / 2
            )
        style_class = "mermaid-edge-path"
        if edge.style == "dotted":
            style_class += " mermaid-edge-dotted"
        elif edge.style == "thick":
            style_class += " mermaid-edge-thick"
        edge_parts.append(
            f'<path class="{style_class}" d="{path}"/>'
            f'<polygon class="mermaid-arrow" points="{_arrowhead_points(tip_x, tip_y, arrow_direction)}"/>'
        )
        if edge.label:
            label_x, label_y = label_anchor
            label_width = _display_width(edge.label) * 6.6 + 12.0
            label_height = 21.0
            label_parts.append(
                f'<g class="mermaid-edge-label-group">'
                f'<rect class="mermaid-edge-label-bg" x="{_fmt(label_x - label_width / 2)}" '
                f'y="{_fmt(label_y - label_height / 2)}" width="{_fmt(label_width)}" '
                f'height="{label_height}" rx="4"/>'
                f'<text class="mermaid-edge-label" x="{_fmt(label_x)}" y="{_fmt(label_y)}">'
                f"{html.escape(edge.label)}</text></g>"
            )

    node_parts = [_render_node(geoms[node_id]) for node_id in graph.nodes]

    min_x, min_y, max_x, max_y = bounds
    padding = 24.0
    view_x = min_x - padding
    view_y = min_y - padding
    view_width = max_x - min_x + padding * 2
    view_height = max_y - min_y + padding * 2
    direction_label = graph.direction
    title = html.escape(f"Mermaid flowchart {direction_label}")
    return (
        f'<svg class="mermaid-svg" viewBox="'
        f'{_fmt(view_x)} {_fmt(view_y)} {_fmt(view_width)} {_fmt(view_height)}" '
        f'width="{_fmt(view_width)}" height="{_fmt(view_height)}" '
        f'role="img" aria-label="{title}">'
        f"<title>{title}</title>"
        + "".join(edge_parts)
        + "".join(label_parts)
        + "".join(node_parts)
        + "</svg>"
    )


def render_mermaid_figure(source: str) -> str:
    """Wrap the rendered SVG in a semantic figure element."""
    graph = parse_flowchart(source)
    svg = _render_svg_from_graph(graph)
    direction = html.escape(graph.direction)
    width_match = re.search(r'width="([0-9.]+)"', svg)
    view_width = float(width_match.group(1)) if width_match else 0.0
    wide_attr = ' data-mermaid-wide="true"' if view_width > 980.0 else ""
    hint = (
        '\n<figcaption class="mermaid-scroll-hint">可横向滚动查看完整流程图</figcaption>'
        if wide_attr
        else ""
    )
    return (
        f'<figure class="mermaid-diagram" data-mermaid-direction="{direction}"{wide_attr}>\n'
        f"{svg}{hint}\n"
        f"</figure>\n"
    )


FENCE_OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})\s*([^\s`]*)")


def find_mermaid_blocks(body: str) -> list[tuple[int, str]]:
    """Return (1-based opening line number, content) for every mermaid fence."""
    lines = body.splitlines()
    blocks: list[tuple[int, str]] = []
    index = 0
    while index < len(lines):
        match = FENCE_OPEN_RE.match(lines[index])
        if not match:
            index += 1
            continue
        marker = match.group(1)
        info = match.group(2).strip().lower()
        start_line = index + 1
        closing_re = re.compile(rf"^\s*{re.escape(marker[0])}{{{len(marker)},}}\s*$")
        index += 1
        content_lines: list[str] = []
        while index < len(lines) and not closing_re.match(lines[index]):
            content_lines.append(lines[index])
            index += 1
        if info == "mermaid":
            blocks.append((start_line, "\n".join(content_lines)))
        index += 1
    return blocks