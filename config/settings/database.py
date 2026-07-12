"""
Database Configuration.

Implementation Bible
Chapter 2

Only development database configuration is active.

Production database configuration remains a placeholder.
"""

from __future__ import annotations

import os

from .base import BASE_DIR

DATABASES = {
    "default": {
        "ENGINE": os.getenv(
            "DATABASE_ENGINE",
            "django.db.backends.sqlite3",
        ),
        "NAME": BASE_DIR / os.getenv(
            "DATABASE_NAME",
            "db.sqlite3",
        ),
    }
}

POSTGRES_PLACEHOLDER = {
    "ENGINE": "django.db.backends.postgresql",
    "NAME": "",
    "USER": "",
    "PASSWORD": "",
    "HOST": "",
    "PORT": "",
}
