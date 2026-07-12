"""
Production Configuration

Implementation Bible
Chapter 2

This module is intentionally limited to production
configuration placeholders.

Production deployment is outside Chapter 2.
"""

from __future__ import annotations

from .base import *
from .database import DATABASES
from .logging import LOGGING
from .security import *

DEBUG = False