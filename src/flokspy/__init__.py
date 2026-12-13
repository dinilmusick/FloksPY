"""ULTRST-Armada reusable UI components built on FrnlPY and KloksPY."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Dict

from frnlpy import StateStore


@dataclass(frozen=True)
class ComponentSpec:
    name: str
    renderer: Callable[[Dict[str, Any], StateStore], str]
    props: Dict[str, Any] = field(default_factory=dict)


class ComponentRegistry:
    """Registry for reusable UI components bound to FrnlPY state."""

    def __init__(self, store: StateStore | None = None) -> None:
        self.store = store or StateStore()
        self._components: Dict[str, ComponentSpec] = {}

    def register(self, spec: ComponentSpec) -> None:
        self._components[spec.name] = spec

    def render(self, name: str, props: Dict[str, Any] | None = None) -> str:
        spec = self._components[name]
        merged = {**spec.props, **(props or {})}
        return spec.renderer(merged, self.store)


__all__ = ["ComponentRegistry", "ComponentSpec"]
