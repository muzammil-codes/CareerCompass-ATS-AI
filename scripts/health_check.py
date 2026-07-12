#!/usr/bin/env python3
"""
CareerCompass+ATS AI

Project Health Check Utility

Implementation Bible
Chapter 1 — Development Infrastructure
Batch 4A

Purpose
-------
Performs basic project validation before development begins.

This script intentionally validates only the project foundation.

It must NOT perform business validation, database validation,
or Intelligence Engine validation, as those belong to later
implementation chapters.
"""

from __future__ import annotations

import platform
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_DIRECTORIES = (
    "config",
    "apps",
    "services",
    "core",
    "ai",
    "docs",
    "tests",
    "templates",
    "static",
    "media",
    "scripts",
    "logs",
    "backups",
)

REQUIRED_FILES = (
    "manage.py",
    "README.md",
    ".gitignore",
    "requirements.txt",
    "requirements-dev.txt",
    ".env.example",
)


def check_python_version() -> bool:
    """
    Verify the project is running on the supported Python runtime.
    """
    major = sys.version_info.major
    minor = sys.version_info.minor

    return major == 3 and minor == 11


def check_directory_structure() -> list[str]:
    """
    Ensure all required project directories exist.
    """
    missing: list[str] = []

    for directory in REQUIRED_DIRECTORIES:
        if not (PROJECT_ROOT / directory).exists():
            missing.append(directory)

    return missing


def check_required_files() -> list[str]:
    """
    Ensure foundational repository files exist.
    """
    missing: list[str] = []

    for filename in REQUIRED_FILES:
        if not (PROJECT_ROOT / filename).exists():
            missing.append(filename)

    return missing


def print_header() -> None:
    print("=" * 65)
    print("CareerCompass+ATS AI")
    print("Project Health Check")
    print("=" * 65)


def print_result(title: str, passed: bool) -> None:
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {title}")


def main() -> int:
    """
    Execute the project health check.
    """

    print_header()

    print(f"Python : {platform.python_version()}")
    print(f"Platform : {platform.system()} {platform.release()}")
    print()

    version_ok = check_python_version()
    print_result("Python 3.11.x", version_ok)

    missing_dirs = check_directory_structure()
    print_result(
        "Project Directory Structure",
        len(missing_dirs) == 0,
    )

    if missing_dirs:
        print("Missing Directories:")
        for item in missing_dirs:
            print(f"  - {item}")

    missing_files = check_required_files()
    print_result(
        "Repository Foundation",
        len(missing_files) == 0,
    )

    if missing_files:
        print("Missing Files:")
        for item in missing_files:
            print(f"  - {item}")

    success = (
        version_ok
        and not missing_dirs
        and not missing_files
    )

    print()
    print("=" * 65)

    if success:
        print("Project foundation verification completed successfully.")
        return 0

    print("Project foundation verification failed.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())