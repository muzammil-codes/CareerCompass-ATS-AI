#!/usr/bin/env python3
"""
CareerCompass+ATS AI.

Bootstrap Script.

Implementation Bible
Chapter 2 — Development Environment & Professional Setup

Purpose
-------
Automates the initial setup of the development environment.

Responsibilities:
    - Verify Python version
    - Check virtual environment
    - Install dependencies
    - Generate .env from template if missing
    - Run environment validation
    - Run dependency validation
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import NoReturn

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_TEMPLATE = PROJECT_ROOT / ".env.example"
ENV_FILE = PROJECT_ROOT / ".env"


def print_header() -> None:
    """Print the bootstrap header."""
    print("=" * 70)
    print("CareerCompass+ATS AI — Bootstrap")
    print("=" * 70)


def print_status(message: str, success: bool = True) -> None:
    """Print a status message with checkmark or cross."""
    status = "✓" if success else "✗"
    print(f"[{status}] {message}")


def check_python_version() -> bool:
    """Ensure Python 3.11.x is being used."""
    version = sys.version_info
    ok = version.major == 3 and version.minor == 11
    print_status(f"Python {version.major}.{version.minor}", ok)
    return ok


def check_virtualenv() -> bool:
    """Verify that a virtual environment is active."""
    in_venv = hasattr(sys, "real_prefix") or (
        hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix
    )
    print_status("Virtual environment active", in_venv)
    return in_venv


def install_dependencies() -> bool:
    """Install runtime and development dependencies."""
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements-dev.txt"],
            cwd=PROJECT_ROOT,
            check=True,
            capture_output=True,
        )
        print_status("Dependencies installed", True)
        return True
    except subprocess.CalledProcessError as e:
        print_status(f"Dependency installation failed: {e.stderr.decode()}", False)
        return False


def ensure_env_file() -> bool:
    """Create .env from .env.example if it does not exist."""
    if ENV_FILE.exists():
        print_status(".env already exists", True)
        return True

    if not ENV_TEMPLATE.exists():
        print_status(".env.example not found", False)
        return False

    try:
        content = ENV_TEMPLATE.read_text()
        ENV_FILE.write_text(content)
        print_status("Created .env from template", True)
        return True
    except OSError as e:
        print_status(f"Failed to create .env: {e}", False)
        return False


def run_health_check() -> bool:
    """Execute the project health check."""
    try:
        subprocess.run(
            [sys.executable, "scripts/health_check.py"],
            cwd=PROJECT_ROOT,
            check=True,
            capture_output=True,
        )
        print_status("Health check passed", True)
        return True
    except subprocess.CalledProcessError as e:
        print_status(f"Health check failed: {e.stderr.decode()}", False)
        return False


def main() -> NoReturn:
    """Run the bootstrap process."""
    print_header()

    steps = [
        check_python_version,
        check_virtualenv,
        ensure_env_file,
        install_dependencies,
        run_health_check,
    ]

    all_passed = True
    for step in steps:
        if not step():
            all_passed = False
            break

    print()
    print("=" * 70)
    if all_passed:
        print("Bootstrap completed successfully.")
        print("You may now begin development.")
        sys.exit(0)
    else:
        print("Bootstrap failed. Please resolve the issues above.")
        sys.exit(1)


if __name__ == "__main__":
    raise SystemExit(main())
