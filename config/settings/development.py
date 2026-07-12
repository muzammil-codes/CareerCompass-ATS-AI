"""
Development Configuration.

Implementation Bible
Chapter 2
"""

from __future__ import annotations

import os

from .base import *  # noqa: F403
from .security import *  # noqa: F403

DEBUG = os.getenv(
    "DEBUG",
    "True",
).lower() == "true"

EMAIL_BACKEND = (
    "django.core.mail.backends.console.EmailBackend"
)
