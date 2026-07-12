"""
General helper functions.
"""

import hashlib


def generate_hash(content: str) -> str:
    """Generate a SHA-256 hash of the given content."""
    return hashlib.sha256(content.encode()).hexdigest()


def safe_filename(filename: str) -> str:
    """Sanitize a filename for safe storage."""
    return ''.join(c for c in filename if c.isalnum() or c in '._-')