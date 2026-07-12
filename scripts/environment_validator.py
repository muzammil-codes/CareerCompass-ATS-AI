#!/usr/bin/env python3
"""
CareerCompass+ATS AI.

Environment Validator.

Implementation Bible
Chapter 2 — Development Environment & Professional Setup

Purpose
-------
Validate that the development environment is correctly configured.

Checks performed:
    - Required environment variables are set
    - Python version matches
    - Django version is compatible
    - Database engine is appropriate (SQLite in development)
    - Configuration modules are importable
    - Directory structure is correct
    - Required files exist
"""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import NoReturn

# --- Add project root to sys.path so 'config' can be imported ---
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Set Django settings module before importing django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

import django  # noqa: E402
from django.conf import settings  # noqa: E402


class EnvironmentValidator:
    """Validate all aspects of the development environment."""

    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        # Ensure Django is configured
        django.setup()

    def validate_all(self) -> bool:
        """Run all validations."""
        self.check_python_version()
        self.check_django_version()
        self.check_settings_module()
        self.check_environment_variables()
        self.check_database_config()
        self.check_required_dirs()
        self.check_required_files()

        return len(self.errors) == 0

    def check_python_version(self) -> None:
        """Ensure Python 3.11.x is used."""
        version = sys.version_info
        if version.major == 3 and version.minor == 11:
            self._log_ok(f"Python {version.major}.{version.minor}")
        else:
            self._log_error(f"Python {version.major}.{version.minor} (expected 3.11.x)")

    def check_django_version(self) -> None:
        """Verify Django version is 5.x."""
        try:
            from django import VERSION
            if VERSION[0] == 5:
                self._log_ok(f"Django {'.'.join(map(str, VERSION[:2]))}")
            else:
                self._log_error(
                    f"Django {'.'.join(map(str, VERSION[:2]))} (expected 5.x)"
                )
        except ImportError:
            self._log_error("Django is not installed")

    def check_settings_module(self) -> None:
        """Ensure Django settings can be imported."""
        try:
            import config.settings  # noqa: F401
            self._log_ok("Settings module importable")
        except ImportError as e:
            self._log_error(f"Settings import failed: {e}")

    def check_environment_variables(self) -> None:
        """Verify critical .env variables are set."""
        required = [
            "SECRET_KEY",
            "DEBUG",
            "ALLOWED_HOSTS",
            "DATABASE_ENGINE",
            "DATABASE_NAME",
        ]
        for var in required:
            if os.getenv(var):
                self._log_ok(f"{var} set")
            else:
                self._log_error(f"{var} not set in environment")

    def check_database_config(self) -> None:
        """Ensure database configuration is correct for development."""
        try:
            db_engine = settings.DATABASES["default"]["ENGINE"]
            if "sqlite3" in db_engine:
                self._log_ok("Database: SQLite (development)")
            else:
                self._log_warning(f"Database: {db_engine} (not SQLite)")
        except (AttributeError, KeyError):
            self._log_error("Database configuration not accessible")

    def check_required_dirs(self) -> None:
        """Check that required top-level directories exist."""
        required = [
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
        ]
        for d in required:
            if (PROJECT_ROOT / d).is_dir():
                self._log_ok(f"Directory: {d}")
            else:
                self._log_error(f"Directory missing: {d}")

    def check_required_files(self) -> None:
        """Check that required files exist."""
        required = [
            ".env",
            "manage.py",
            "requirements.txt",
            "requirements-dev.txt",
        ]
        for f in required:
            if (PROJECT_ROOT / f).is_file():
                self._log_ok(f"File: {f}")
            else:
                self._log_error(f"File missing: {f}")

    def _log_ok(self, message: str) -> None:
        print(f"[✓] {message}")

    def _log_warning(self, message: str) -> None:
        self.warnings.append(message)
        print(f"[⚠] {message}")

    def _log_error(self, message: str) -> None:
        self.errors.append(message)
        print(f"[✗] {message}")

    def print_summary(self) -> None:
        """Print a summary of validation results."""
        print("\nSummary:")
        if self.errors:
            print(f"  {len(self.errors)} error(s) found")
        if self.warnings:
            print(f"  {len(self.warnings)} warning(s)")
        if not self.errors and not self.warnings:
            print("  Environment is fully validated.")


def main() -> NoReturn:
    """Run the environment validator."""
    print("=" * 70)
    print("CareerCompass+ATS AI — Environment Validator")
    print("=" * 70)

    validator = EnvironmentValidator()
    success = validator.validate_all()
    validator.print_summary()

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    raise SystemExit(main())
