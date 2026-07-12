"""
CareerCompass+ATS AI

Configuration Package

Implementation Bible
Chapter 2 — Development Environment & Professional Setup

This package centralizes Django configuration into modular,
responsibility-oriented modules.

The Development Configuration Manager introduced in Chapter 2
provides a scalable configuration architecture while preserving
the Engineering Bible's separation of concerns.

Business logic must never be placed inside this package.
"""

from .development import *  # noqa: F401,F403