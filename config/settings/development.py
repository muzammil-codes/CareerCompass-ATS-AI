"""
Development Configuration

Implementation Bible
Chapter 2
"""

from __future__ import annotations

import os

from .base import *
from .database import DATABASES
from .logging import LOGGING
from .security import *

DEBUG = os.getenv(
    "DEBUG",
    "True",
).lower() == "true"

EMAIL_BACKEND = (
    "django.core.mail.backends.console.EmailBackend"
)