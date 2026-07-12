#!/usr/bin/env python3
"""
CareerCompass+ATS AI.

Project Health Check Utility.

Implementation Bible
Chapter 2 — Development Environment & Professional Setup

Purpose
-------
Performs comprehensive project validation.

This script now includes:
    - Python version check
    - Directory structure check
    - File presence check
    - Environment validation (via environment_validator)
    - Dependency validation (via dependency_validator)

It remains infrastructure-only and does not test business logic.
"""

from __future__ import annotations

import platform
import sys
from pathlib import Path

# Import the validators (they must be in the same directory)
from dependency_validator import validate_dependencies
from environment_validator import EnvironmentValidator

PROJECT_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_DIRECTORIES = (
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

REQUIRED_FILES = (
    "manage.py",
    "README.md",
    ".gitignore",
    "requirements.txt",
    "requirements-dev.txt",
    ".env.example",
    ".env",
)


def check_python_version() -> bool:
    """Verify the project is running on the supported Python runtime."""
    major = sys.version_info.major
    minor = sys.version_info.minor
    return major == 3 and minor == 11


def check_directory_structure() -> list[str]:
    """Ensure all required project directories exist."""
    missing = []
    for directory in REQUIRED_DIRECTORIES:
        if not (PROJECT_ROOT / directory).exists():
            missing.append(directory)
    return missing


def check_required_files() -> list[str]:
    """Ensure foundational repository files exist."""
    missing = []
    for filename in REQUIRED_FILES:
        if not (PROJECT_ROOT / filename).exists():
            missing.append(filename)
    return missing


def print_header() -> None:
    """Print the health check header."""
    print("=" * 70)
    print("CareerCompass+ATS AI")
    print("Project Health Check")
    print("=" * 70)


def print_result(title: str, passed: bool) -> None:
    """Print a test result."""
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {title}")


def main() -> int:
    """Execute the project health check."""
    print_header()

    print(f"Python : {platform.python_version()}")
    print(f"Platform : {platform.system()} {platform.release()}")
    print()

    # 1. Python version
    version_ok = check_python_version()
    print_result("Python 3.11.x", version_ok)

    # 2. Directory structure
    missing_dirs = check_directory_structure()
    print_result("Project Directory Structure", len(missing_dirs) == 0)
    if missing_dirs:
        print("Missing Directories:")
        for item in missing_dirs:
            print(f"  - {item}")

    # 3. Required files
    missing_files = check_required_files()
    print_result("Repository Foundation", len(missing_files) == 0)
    if missing_files:
        print("Missing Files:")
        for item in missing_files:
            print(f"  - {item}")

    # 4. Environment validation
    print("\n--- Environment Validation ---")
    env_validator = EnvironmentValidator()
    env_ok = env_validator.validate_all()
    print_result("Environment Configuration", env_ok)

    # 5. Dependency validation
    print("\n--- Dependency Validation ---")
    dep_ok, dep_msgs = validate_dependencies()
    for msg in dep_msgs:
        print(f"  {msg}")
    print_result("Dependencies", dep_ok)

    success = (
        version_ok
        and not missing_dirs
        and not missing_files
        and env_ok
        and dep_ok
    )

    print()
    print("=" * 70)
    if success:
        print("Health check completed successfully.")
        return 0
    else:
        print("Health check failed. Please address the issues above.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
