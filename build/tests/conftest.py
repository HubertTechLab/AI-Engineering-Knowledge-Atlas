"""Shared pytest fixtures and helpers."""

from __future__ import annotations

import pathlib
import shutil
import sys

import pytest
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
BUILD_DIR = REPO_ROOT / "build"
sys.path.insert(0, str(BUILD_DIR))

from validators.common import Report, load_config, load_registry  # noqa: E402

IGNORED = shutil.ignore_patterns(".venv", "__pycache__", ".pytest_cache", "dist", ".git")


@pytest.fixture(scope="session")
def repo() -> pathlib.Path:
    return REPO_ROOT


@pytest.fixture()
def sandbox(tmp_path: pathlib.Path) -> pathlib.Path:
    """A throwaway copy of the repository used for negative tests."""
    target = tmp_path / "repo"
    shutil.copytree(REPO_ROOT, target, ignore=IGNORED)
    return target


@pytest.fixture(scope="session")
def cfg() -> dict:
    return load_config(REPO_ROOT)


@pytest.fixture(scope="session")
def nodes() -> list[dict]:
    return load_registry(REPO_ROOT, "registry/nodes.yaml")


def load_items(repo: pathlib.Path, relative: str) -> tuple[dict, list[dict]]:
    document = yaml.safe_load((repo / relative).read_text(encoding="utf-8"))
    return document, document["items"]


def save_items(repo: pathlib.Path, relative: str, document: dict) -> None:
    (repo / relative).write_text(
        yaml.safe_dump(document, allow_unicode=True, sort_keys=False, width=4096),
        encoding="utf-8",
    )


def new_report() -> Report:
    return Report()