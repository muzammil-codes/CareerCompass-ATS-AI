"""
Common validation utilities.
"""

import re
from typing import Any, Dict


def validate_email(email: str) -> bool:
    """Validate email format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_url(url: str) -> bool:
    """Validate URL format."""
    pattern = r'^https?://[^\s/$.?#].[^\s]*$'
    return bool(re.match(pattern, url))


def validate_cgpa(cgpa: float) -> bool:
    """Validate CGPA is between 0 and 10."""
    return 0.0 <= cgpa <= 10.0