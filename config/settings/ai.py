"""
AI Configuration.

Implementation Bible
Chapter 2

Purpose
-------
Provides centralized AI configuration placeholders.

No AI Gateway, provider integration,
prompt execution, or business functionality
is implemented in this chapter.
"""

from __future__ import annotations

import os

AI_CONFIGURATION = {
    "provider": os.getenv(
        "AI_PROVIDER",
        "",
    ),
    "api_key": os.getenv(
        "GEMINI_API_KEY",
        "",
    ),
    "enabled": False,
}
