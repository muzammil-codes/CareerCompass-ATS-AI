"""
Security Configuration.

Implementation Bible
Chapter 2

Contains security-related configuration shared across environments.
Production hardening will be expanded in later chapters.
"""

SESSION_COOKIE_HTTPONLY = True

CSRF_COOKIE_HTTPONLY = True

X_FRAME_OPTIONS = "DENY"

SECURE_CONTENT_TYPE_NOSNIFF = True
