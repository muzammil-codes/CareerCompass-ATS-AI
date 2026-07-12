"""
CareerCompass+ATS AI

Project Foundation Tests

Implementation Bible
Chapter 1

These tests verify only the repository and Django foundation.

Business functionality is intentionally outside the scope of
Chapter 1.
"""

from __future__ import annotations

import importlib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def test_repository_structure() -> None:
    """
    Verify the required top-level directories exist.
    """

    required = (
        "config",
        "apps",
        "services",
        "core",
        "ai",
        "docs",
        "tests",
        "scripts",
        "templates",
        "static",
        "media",
        "logs",
        "backups",
    )

    for directory in required:
        assert (BASE_DIR / directory).is_dir()


def test_repository_files() -> None:
    """
    Verify the required repository files exist.
    """

    required = (
        "README.md",
        ".gitignore",
        "requirements.txt",
        "requirements-dev.txt",
        ".env.example",
        "manage.py",
    )

    for filename in required:
        assert (BASE_DIR / filename).is_file()


def test_config_package_importable() -> None:
    """
    The Django configuration package should be importable.
    """

    module = importlib.import_module("config")

    assert module is not None
