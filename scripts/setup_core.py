#!/usr/bin/env python3
"""
Setup Core Infrastructure.

Creates the core/ directory with the Core Engine Framework (CEF),
Service Registry, confidence utilities, event bus, and other
shared infrastructure modules.

Skips existing directories/files to preserve any manual work.
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CORE_DIR = PROJECT_ROOT / "core"

# Files to create with their content
FILES = {
    "__init__.py": '''"""
Core Infrastructure Package

Shared components used across all Intelligence Engines and services.
This package contains the Core Engine Framework (CEF), Service Registry,
confidence utilities, logging, validation, and other cross-cutting concerns.
"""
''',

    "base_engine.py": '''"""
Core Engine Framework (CEF).

Base class for all Intelligence Engines.
Provides common functionality: logging, confidence, validation, error handling,
and integration with the AI Gateway and Event Bus.
"""

from abc import ABC, abstractmethod
from typing import Any, Optional


class BaseIntelligenceEngine(ABC):
    """All Intelligence Engines inherit from this base."""

    def __init__(self, context: Optional[dict[str, Any]] = None) -> None:
        self.context = context or {}
        self.logger = self._get_logger()
        self._result: dict[str, Any] = {}

    def _get_logger(self):
        """Placeholder - will be replaced with proper logging."""
        import logging
        return logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def validate_input(self, input_data: Any) -> None:
        """Validate engine input. Raise exception if invalid."""
        pass

    @abstractmethod
    def process(self, input_data: Any) -> dict[str, Any]:
        """Core processing logic. Must return a dictionary with results."""
        pass

    def calculate_confidence(self, output: dict[str, Any]) -> float:
        """Calculate confidence for the output. Override per engine."""
        return 0.95  # Default high confidence

    def run(self, input_data: Any) -> dict[str, Any]:
        """Standard lifecycle: validate -> process -> confidence -> log."""
        self.logger.info(f"Starting {self.__class__.__name__}")
        self.validate_input(input_data)
        result = self.process(input_data)
        result["confidence"] = self.calculate_confidence(result)
        result["engine"] = self.__class__.__name__
        self.logger.info(f"Completed {self.__class__.__name__}")
        self._result = result
        return result

    def get_result(self) -> dict[str, Any]:
        """Return the last result."""
        return self._result
''',

    "service_registry.py": '''"""
Service Registry.

Central registry for all Intelligence Engine services.
Allows services to be looked up by name, enabling loose coupling.
"""

from typing import ClassVar, Optional


class ServiceRegistry:
    """Singleton registry for services."""

    _instance = None
    _services: ClassVar[dict[str, object]] = {}

    def __new__(cls):
        """Create singleton instance."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def register(self, name: str, service: object) -> None:
        """Register a service instance."""
        self._services[name] = service

    def get(self, name: str) -> Optional[object]:
        """Retrieve a service by name."""
        return self._services.get(name)

    def list_services(self) -> list:
        """List all registered service names."""
        return list(self._services.keys())

    def clear(self) -> None:
        """Clear all services (useful for testing)."""
        self._services.clear()
''',

    "confidence.py": '''"""
Confidence Propagation System (CPS).

Utilities for calculating and propagating confidence scores across engines.
"""


def propagate_confidence(input_confidence: float, weight: float = 1.0) -> float:
    """Propagate confidence from upstream engine to downstream."""
    return input_confidence * weight


def combine_confidences(confidences: list) -> float:
    """Combine multiple confidence scores using weighted average."""
    if not confidences:
        return 0.0
    return sum(confidences) / len(confidences)
''',

    "events.py": '''"""
Internal Event Bus.

Publish-subscribe system for decoupling Intelligence Engines.
"""

from typing import Callable, ClassVar


class EventBus:
    """Simple in-memory event bus."""

    _instance = None
    _handlers: ClassVar[dict[str, list[Callable]]] = {}

    def __new__(cls):
        """Create singleton instance."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def subscribe(self, event_type: str, handler: Callable) -> None:
        """Subscribe a handler to an event type."""
        if event_type not in self._handlers:
            self._handlers[event_type] = []
        self._handlers[event_type].append(handler)

    def publish(self, event_type: str, data: dict) -> None:
        """Publish an event to all subscribed handlers."""
        for handler in self._handlers.get(event_type, []):
            handler(data)
''',

    "logger.py": '''"""Centralized logging configuration."""\n\nimport logging\n\n\ndef get_logger(name: str) -> logging.Logger:\n    """Get a logger instance with the given name."""\n    return logging.getLogger(name)\n''',  # noqa: E501

    "validators.py": '''"""Common validation utilities."""\n\nimport re\n\n\ndef validate_email(email: str) -> bool:\n    """Validate email format."""\n    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$'\n    return bool(re.match(pattern, email))\n\n\ndef validate_url(url: str) -> bool:\n    """Validate URL format."""\n    pattern = r'^https?://[^\\s/$.?#].[^\\s]*$'\n    return bool(re.match(pattern, url))\n\n\ndef validate_cgpa(cgpa: float) -> bool:\n    """Validate CGPA is between 0 and 10."""\n    return 0.0 <= cgpa <= 10.0\n''',  # noqa: E501

    "constants.py": '''"""Project-wide constants."""\n\n# File upload limits\nMAX_UPLOAD_SIZE = 10 * 1024 * 1024  # 10 MB\n\n# Supported resume formats\nSUPPORTED_RESUME_FORMATS = [".pdf", ".docx"]\n\n# Default confidence values\nDEFAULT_CONFIDENCE = 0.95\n\n# Logging\nLOG_LEVEL = "INFO"\n''',  # noqa: E501

    "exceptions.py": '''"""Base exceptions for the project."""\n\n\nclass CareerCompassError(Exception):\n    """Base exception for all project errors."""\n\n\nclass ConfigurationError(CareerCompassError):\n    """Raised when configuration is invalid."""\n\n\nclass ValidationError(CareerCompassError):\n    """Raised when input validation fails."""\n\n\nclass EngineError(CareerCompassError):\n    """Base exception for Intelligence Engine errors."""\n\n\nclass ResumeParserError(EngineError):\n    """Raised when resume parsing fails."""\n\n\nclass ATSCalculationError(EngineError):\n    """Raised when ATS scoring fails."""\n\n\nclass AIServiceError(CareerCompassError):\n    """Raised when AI service communication fails."""\n''',  # noqa: E501

    "middleware.py": '''"""Custom Django middleware."""\n\nimport time\n\nfrom django.http import HttpRequest, HttpResponse\n\n\nclass RequestLoggingMiddleware:\n    """Log request details and execution time."""\n\n    def __init__(self, get_response):\n        self.get_response = get_response\n\n    def __call__(self, request: HttpRequest) -> HttpResponse:\n        """Process the request and log execution time."""\n        start_time = time.time()\n        response = self.get_response(request)\n        _duration = time.time() - start_time  # Reserved for future logging\n        # TODO: Add proper logging\n        return response\n''',  # noqa: E501

    "permissions.py": '''"""Role-based access control helpers."""\n\n\nclass Role:\n    """User role constants."""\n    STUDENT = "student"\n    FACULTY = "faculty"\n    ADMIN = "admin"\n    SUPER_ADMIN = "super_admin"\n\n\ndef has_permission(user_role: str, required_role: str) -> bool:\n    """Check if a user role meets the required role."""\n    role_hierarchy = {\n        Role.STUDENT: 1,\n        Role.FACULTY: 2,\n        Role.ADMIN: 3,\n        Role.SUPER_ADMIN: 4,\n    }\n    return role_hierarchy.get(user_role, 0) >= role_hierarchy.get(required_role, 0)\n''',  # noqa: E501

    "storage.py": '''"""File storage abstractions."""\n\nfrom pathlib import Path\n\n\nclass ResumeStorage:\n    """Handles resume file storage."""\n\n    def __init__(self, base_path: Path):\n        self.base_path = base_path\n\n    def get_user_path(self, user_id: int) -> Path:\n        """Get the storage path for a specific user."""\n        return self.base_path / str(user_id)\n\n    def save_resume(self, user_id: int, filename: str, content: bytes) -> Path:\n        """Save a resume file for a user."""\n        user_dir = self.get_user_path(user_id)\n        user_dir.mkdir(parents=True, exist_ok=True)\n        filepath = user_dir / filename\n        with open(filepath, "wb") as f:\n            f.write(content)\n        return filepath\n''',  # noqa: E501

    "helpers.py": '''"""General helper functions."""\n\nimport hashlib\n\n\ndef generate_hash(content: str) -> str:\n    """Generate a SHA-256 hash of the given content."""\n    return hashlib.sha256(content.encode()).hexdigest()\n\n\ndef safe_filename(filename: str) -> str:\n    """Sanitize a filename for safe storage."""\n    return "".join(c for c in filename if c.isalnum() or c in "._-")\n''',  # noqa: E501
}


def main():
    """Create missing core files."""
    print("=" * 60)
    print("Setting up core infrastructure...")
    print("=" * 60)

    # Ensure core/ exists
    if not CORE_DIR.exists():
        CORE_DIR.mkdir(parents=True)
        print("[✓] Created core/ directory")
    else:
        print("[○] core/ directory already exists")

    created_count = 0
    skipped_count = 0

    for filename, content in FILES.items():
        filepath = CORE_DIR / filename

        if not filepath.exists():
            filepath.write_text(content)
            print(f"[✓] Created core/{filename}")
            created_count += 1
        else:
            print(f"[○] core/{filename} already exists (skipped)")
            skipped_count += 1

    print("\n" + "=" * 60)
    print(f"Summary: {created_count} files created, {skipped_count} skipped.")
    print("Core infrastructure setup complete.")
    print("=" * 60)


if __name__ == "__main__":
    main()
