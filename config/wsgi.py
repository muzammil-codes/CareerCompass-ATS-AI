"""
WSGI configuration for CareerCompass+ATS AI.

Chapter:
    Implementation Bible - Chapter 1
Batch:
    Batch 2B - Django Foundation

This file exposes the WSGI application object used by
WSGI-compatible web servers.

No application-specific behavior belongs here.
"""

from __future__ import annotations

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "config.settings",
)

application = get_wsgi_application()
