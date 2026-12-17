"""Shared types and helpers for the Atlas validators.

Authority note: this module never writes to the repository. Validation only
reads registry files, schemas and Markdown content, and reports issues.
"""

from __future__ import annotations

import dataclasses
import json
import pathlib
from typing import Any

import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]

BLOCKING_LEVELS = ("ERROR", "CRITICAL")
LEVELS = ("ERROR", "CRITICAL", "WARNING", "INFO")


@dataclasses.dataclass(frozen=True)
class Issue:
    level: str
    check: str
    message: str
    location: str = ""

    def as_dict(self) -> dict[str, str]:
        return {
            "level": self.level,
            "check": self.check,
            "message": self.message,
            "location": self.location,
        }

    def render(self) -> str:
        suffix = f" [{self.location}]" if self.location else ""
        return f"{self.level:<8} {self.check}: {self.message}{suffix}"


class Report:
    """Collects issues and exposes blocking state."""

    def __init__(self) -> None:
        self.issues: list[Issue] = []

    def add(self, level: str, check: str, message: str, location: str = "") -> None:
        if level not in LEVELS:
            raise ValueError(f"unknown level: {level}")
        self.issues.append(Issue(level=level, check=check, message=message, location=location))

    def error(self, check: str, message: str, location: str = "") -> None:
        self.add("ERROR", check, message, location)

    def critical(self, check: str, message: str, location: str = "") -> None:
        self.add("CRITICAL", check, message, location)

    def warning(self, check: str, message: str, location: str = "") -> None:
        self.add("WARNING", check, message, location)

    def info(self, check: str, message: str, location: str = "") -> None:
        self.add("INFO", check, message, location)

    def count(self, level: str) -> int:
        return sum(1 for issue in self.issues if issue.level == level)

    def counts(self) -> dict[str, int]:
        return {level: self.count(level) for level in LEVELS}

    @property
    def blocking(self) -> list[Issue]:
        return [issue for issue in self.issues if issue.level in BLOCKING_LEVELS]

    def sorted_issues(self) -> list[Issue]:
        order = {level: index for index, level in enumerate(LEVELS)}
        return sorted(self.issues, key=lambda issue: (order[issue.level], issue.check, issue.location))


def repo_path(repo: pathlib.Path, relative: str) -> pathlib.Path:
    return repo / relative


def load_yaml(path: pathlib.Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def load_json(path: pathlib.Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_config(repo: pathlib.Path) -> dict[str, Any]:
    return load_yaml(repo / "config" / "build.yaml")


def load_registry(repo: pathlib.Path, relative: str) -> list[dict[str, Any]]:
    """Load a registry file and return its items list.

    Raises ValueError when the envelope itself is malformed; item-level
    problems are left to the schema validator so they get precise messages.
    """
    document = load_yaml(repo / relative)
    if not isinstance(document, dict):
        raise ValueError(f"{relative}: top level must be a mapping")
    if "schema_version" not in document:
        raise ValueError(f"{relative}: missing schema_version")
    items = document.get("items")
    if not isinstance(items, list):
        raise ValueError(f"{relative}: items must be a list")
    for index, item in enumerate(items):
        if not isinstance(item, dict):
            raise ValueError(f"{relative}: items[{index}] must be a mapping")
    return items


def index_by(items: list[dict[str, Any]], key: str) -> dict[str, dict[str, Any]]:
    return {item[key]: item for item in items if key in item}


def module_document_path(repo: pathlib.Path, cfg: dict[str, Any], node: dict[str, Any]) -> pathlib.Path:
    track_dir = cfg["track_directories"][node["parent_id"]]
    filename = cfg["content"]["module_document_pattern"].format(canonical_id=node["canonical_id"])
    return repo / track_dir / "modules" / filename