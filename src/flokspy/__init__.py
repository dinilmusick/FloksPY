from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple
from gutpy import is_blank
from klokspy import AikoRuntime

@dataclass(frozen=True)
class FloksContract:
    id: str
    surface: str
    version: str = "0.1.0"

    def is_valid(self) -> bool:
        return not is_blank(self.id) and self.surface in ("ui", "canvas-ui")

@dataclass
class CanvasNode:
    id: str
    x: float
    y: float
    width: float = 160.0
    height: float = 80.0
    kind: str = "node"
    selected: bool = False

    def contains(self, px: float, py: float) -> bool:
        return self.x <= px <= self.x + self.width and self.y <= py <= self.y + self.height

@dataclass(frozen=True)
class CanvasEdge:
    src: str
    dst: str
    label: str = ""

@dataclass
class CanvasViewport:
    zoom: float = 1.0
    pan_x: float = 0.0
    pan_y: float = 0.0

    def pan(self, dx: float, dy: float) -> None:
        self.pan_x += dx
        self.pan_y += dy

class CanvasGraph:
    def __init__(self) -> None:
        self.nodes: Dict[str, CanvasNode] = {}
        self.edges: List[CanvasEdge] = []
        self.viewport = CanvasViewport()

    def add_node(self, node: CanvasNode) -> None:
        self.nodes[node.id] = node

    def connect(self, src: str, dst: str, label: str = "") -> None:
        self.edges.append(CanvasEdge(src=src, dst=dst, label=label))

    def move_node(self, node_id: str, x: float, y: float) -> bool:
        if node_id not in self.nodes:
            return False
        self.nodes[node_id].x = x
        self.nodes[node_id].y = y
        return True

    def hit_test(self, px: float, py: float) -> Optional[str]:
        for nid, node in self.nodes.items():
            if node.contains(px, py):
                return nid
        return None

class UiRenderer:
    def __init__(self) -> None:
        self.panels: Dict[str, Dict[str, Any]] = {}

    def mount_panel(self, panel_id: str, title: str, props: Optional[Dict[str, Any]] = None) -> None:
        self.panels[panel_id] = {"id": panel_id, "title": title, "props": dict(props or {})}

    def render_summary(self) -> List[str]:
        return [f"{p['id']}:{p['title']}" for p in self.panels.values()]

class FloksRuntime:
    def __init__(self, aiko: Optional[AikoRuntime] = None) -> None:
        self.aiko = aiko or AikoRuntime()
        self.ui = UiRenderer()
        self.canvas = CanvasGraph()
