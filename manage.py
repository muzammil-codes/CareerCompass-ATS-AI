#!/usr/bin/env python
"""
CareerCompass+ATS AI

Django administrative utility.

Chapter:
    Implementation Bible - Chapter 1
Batch:
    Batch 2A - Django Foundation

This file intentionally contains only the standard Django entry point.
No project-specific business logic belongs here.
"""

from __future__ import annotations

import os
import sys


def main() -> None:
    """Run administrative tasks."""
    os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE",
        "config.settings",
    )

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            (
                "Couldn't import Django. "
                "Ensure it is installed and the virtual environment "
                "is activated."
            )
        ) from exc

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()