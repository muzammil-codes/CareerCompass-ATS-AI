"""
File storage abstractions.
"""

import os
from pathlib import Path


class ResumeStorage:
    """Handles resume file storage."""

    def __init__(self, base_path: Path):
        self.base_path = base_path

    def get_user_path(self, user_id: int) -> Path:
        """Get the storage path for a specific user."""
        return self.base_path / str(user_id)

    def save_resume(self, user_id: int, filename: str, content: bytes) -> Path:
        """Save a resume file for a user."""
        user_dir = self.get_user_path(user_id)
        user_dir.mkdir(parents=True, exist_ok=True)
        filepath = user_dir / filename
        with open(filepath, 'wb') as f:
            f.write(content)
        return filepath