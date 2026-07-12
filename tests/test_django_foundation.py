"""
CareerCompass+ATS AI

Django Foundation Tests

Implementation Bible
Chapter 1

Only verifies the Django project foundation.

No application-specific functionality is tested.
"""

from __future__ import annotations

import os

import django


def test_django_initializes() -> None:
    """
    Verify Django can initialize using the project settings.
    """

    os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE",
        "config.settings",
    )

    django.setup()


def test_settings_module() -> None:
    """
    Verify the settings module is importable.
    """

    from django.conf import settings

    assert settings is not None
    assert settings.ROOT_URLCONF == "config.urls"
