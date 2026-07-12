"""
CareerCompass+ATS AI

Compatibility Settings Module

Implementation Bible
Chapter 2 — Development Environment & Professional Setup

Purpose
-------
This module exists solely as a backwards-compatible compatibility
shim during the transition from the single-file configuration
introduced in Chapter 1 to the modular configuration package
introduced in Chapter 2.

All future configuration should be implemented inside:

    config/settings/

This module intentionally contains no configuration logic of its own.
"""

from config.settings.development import *  # noqa: F401,F403