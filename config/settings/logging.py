"""
Logging Configuration.

Implementation Bible
Chapter 2
"""

from __future__ import annotations

import os

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": (
                "%(levelname)s "
                "%(asctime)s "
                "%(name)s "
                "%(message)s"
            )
        }
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "standard",
        }
    },
    "root": {
        "handlers": [
            "console",
        ],
        "level": os.getenv(
            "LOG_LEVEL",
            "INFO",
        ),
    },
}
