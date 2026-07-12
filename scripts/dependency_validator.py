#!/usr/bin/env python3
"""
CareerCompass+ATS AI

Dependency Validator

Implementation Bible
Chapter 2 — Development Environment & Professional Setup

Purpose
-------
Verify that all required dependencies are installed and at the correct versions.

Checks performed:
    - Check installed packages against requirements.txt
    - Detect missing packages
    - Detect version mismatches
    - Detect extra/unlisted packages (optional)
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from typing import NoReturn

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REQUIREMENTS_FILE = PROJECT_ROOT / "requirements.txt"
REQUIREMENTS_DEV_FILE = PROJECT_ROOT / "requirements-dev.txt"


def parse_requirements(file_path: Path) -> dict[str, str]:
    """
    Parse a requirements file into a dict of package name -> version specifier.

    Handles:
        - package==version
        - package>=version
        - package (no version)
        - lines starting with -r (ignore for simplicity)
    """
    deps = {}
    if not file_path.exists():
        return deps

    with file_path.open() as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or line.startswith("-r"):
                continue
            # Extract package name and version specifier
            match = re.match(r"^([a-zA-Z0-9_\-.]+)([><=!]{1,2}[^;]+)?", line)
            if match:
                name = match.group(1)
                version_spec = match.group(2) or ""
                deps[name.lower()] = version_spec
    return deps


def get_installed_packages() -> dict[str, str]:
    """Return dict of installed package names -> version."""
    try:
        output = subprocess.check_output(
            [sys.executable, "-m", "pip", "list", "--format=freeze"],
            text=True,
        )
        packages = {}
        for line in output.splitlines():
            if "==" in line:
                name, version = line.split("==", 1)
                packages[name.lower()] = version
        return packages
    except subprocess.CalledProcessError:
        return {}


def validate_dependencies() -> tuple[bool, list[str]]:
    """
    Validate installed packages against requirements.

    Returns (success, messages)
    """
    messages = []
    required = parse_requirements(REQUIREMENTS_FILE)
    dev_required = parse_requirements(REQUIREMENTS_DEV_FILE)
    all_required = required.copy()
    all_required.update(dev_required)

    installed = get_installed_packages()

    missing = [pkg for pkg in all_required if pkg not in installed]
    if missing:
        messages.append(f"Missing packages: {', '.join(missing)}")

    version_mismatches = []
    for pkg, spec in all_required.items():
        if pkg in installed and spec:
            # Check if version satisfies spec (simple check)
            # For simplicity, we only check exact equality if spec starts with ==
            if spec.startswith("=="):
                expected = spec[2:]
                if installed[pkg] != expected:
                    version_mismatches.append(
                        f"{pkg} installed {installed[pkg]}, expected {expected}"
                    )
    if version_mismatches:
        messages.append(f"Version mismatches: {', '.join(version_mismatches)}")

    # Optional: detect extra installed packages not in requirements
    extras = [pkg for pkg in installed if pkg not in all_required]
    if extras:
        messages.append(f"Extra packages installed (not in requirements): {', '.join(extras)}")

    return (len(missing) == 0 and len(version_mismatches) == 0, messages)


def main() -> NoReturn:
    print("=" * 70)
    print("CareerCompass+ATS AI — Dependency Validator")
    print("=" * 70)

    success, messages = validate_dependencies()
    for msg in messages:
        print(f"  - {msg}")

    print()
    if success:
        print("All dependencies are correctly installed.")
        sys.exit(0)
    else:
        print("Dependency validation failed. Please resolve the issues above.")
        sys.exit(1)


if __name__ == "__main__":
    raise SystemExit(main())