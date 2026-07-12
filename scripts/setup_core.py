#!/usr/bin/env python3
"""
Setup Core Infrastructure

Creates the core/ directory with the Core Engine Framework (CEF),
Service Registry, confidence utilities, event bus, and other
shared infrastructure modules.

Skips existing directories/files to preserve any manual work.
"""

import os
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
Core Engine Framework (CEF)

Base class for all Intelligence Engines.
Provides common functionality: logging, confidence, validation, error handling,
and integration with the AI Gateway and Event Bus.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class BaseIntelligenceEngine(ABC):
    """All Intelligence Engines inherit from this base."""

    def __init__(self, context: Optional[Dict[str, Any]] = None) -> None:
        self.context = context or {}
        self.logger = self._get_logger()
        self._result: Dict[str, Any] = {}

    def _get_logger(self):
        """Placeholder – will be replaced with proper logging."""
        import logging
        return logging.getLogger(self.__class__.__name__)

    @abstractmethod
    def validate_input(self, input_data: Any) -> None:
        """Validate engine input. Raise exception if invalid."""
        pass

    @abstractmethod
    def process(self, input_data: Any) -> Dict[str, Any]:
        """Core processing logic. Must return a dictionary with results."""
        pass

    def calculate_confidence(self, output: Dict[str, Any]) -> float:
        """Calculate confidence for the output. Override per engine."""
        return 0.95  # Default high confidence

    def run(self, input_data: Any) -> Dict[str, Any]:
        """Standard lifecycle: validate → process → confidence → log."""
        self.logger.info(f"Starting {self.__class__.__name__}")
        self.validate_input(input_data)
        result = self.process(input_data)
        result['confidence'] = self.calculate_confidence(result)
        result['engine'] = self.__class__.__name__
        self.logger.info(f"Completed {self.__class__.__name__}")
        self._result = result
        return result

    def get_result(self) -> Dict[str, Any]:
        """Return the last result."""
        return self._result
''',

    "service_registry.py": '''"""
Service Registry

Central registry for all Intelligence Engine services.
Allows services to be looked up by name, enabling loose coupling.
"""

from typing import Dict, Optional, Type


class ServiceRegistry:
    """Singleton registry for services."""

    _instance = None
    _services: Dict[str, object] = {}

    def __new__(cls):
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
Confidence Propagation System (CPS)

Utilities for calculating and propagating confidence scores across engines.
"""

from typing import Any, Dict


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
Internal Event Bus

Publish-subscribe system for decoupling Intelligence Engines.
"""

from typing import Callable, Dict, List


class EventBus:
    """Simple in-memory event bus."""

    _instance = None
    _handlers: Dict[str, List[Callable]] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def subscribe(self, event_type: str, handler: Callable) -> None:
        """Subscribe a handler to an event type."""
        if event_type not in self._handlers:
            self._handlers[event_type] = []
        self._handlers[event_type].append(handler)

    def publish(self, event_type: str, data: Dict) -> None:
        """Publish an event to all subscribed handlers."""
        for handler in self._handlers.get(event_type, []):
            handler(data)
''',

    "logger.py": '''"""
Centralized logging configuration.
"""

import logging


def get_logger(name: str) -> logging.Logger:
    """Get a logger instance with the given name."""
    return logging.getLogger(name)
''',

    "validators.py": '''"""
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
''',

    "constants.py": '''"""
Project-wide constants.
"""

# File upload limits
MAX_UPLOAD_SIZE = 10 * 1024 * 1024  # 10 MB

# Supported resume formats
SUPPORTED_RESUME_FORMATS = ['.pdf', '.docx']

# Default confidence values
DEFAULT_CONFIDENCE = 0.95

# Logging
LOG_LEVEL = 'INFO'
''',

    "exceptions.py": '''"""
Base exceptions for the project.
"""


class CareerCompassException(Exception):
    """Base exception for all project exceptions."""
    pass


class ConfigurationError(CareerCompassException):
    """Raised when configuration is invalid."""
    pass


class ValidationError(CareerCompassException):
    """Raised when input validation fails."""
    pass


class EngineError(CareerCompassException):
    """Base exception for Intelligence Engine errors."""
    pass


class ResumeParserError(EngineError):
    """Raised when resume parsing fails."""
    pass


class ATSCalculationError(EngineError):
    """Raised when ATS scoring fails."""
    pass


class AIServiceError(CareerCompassException):
    """Raised when AI service communication fails."""
    pass
''',

    "middleware.py": '''"""
Custom Django middleware.
"""

from django.http import HttpRequest, HttpResponse
import time


class RequestLoggingMiddleware:
    """Log request details and execution time."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        start_time = time.time()
        response = self.get_response(request)
        duration = time.time() - start_time
        # Log request (placeholder)
        return response
''',

    "permissions.py": '''"""
Role-based access control helpers.
"""

from typing import List


class Role:
    STUDENT = 'student'
    FACULTY = 'faculty'
    ADMIN = 'admin'
    SUPER_ADMIN = 'super_admin'


def has_permission(user_role: str, required_role: str) -> bool:
    """Check if a user role meets the required role."""
    role_hierarchy = {
        Role.STUDENT: 1,
        Role.FACULTY: 2,
        Role.ADMIN: 3,
        Role.SUPER_ADMIN: 4,
    }
    return role_hierarchy.get(user_role, 0) >= role_hierarchy.get(required_role, 0)
''',

    "storage.py": '''"""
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
''',

    "helpers.py": '''"""
General helper functions.
"""

import hashlib


def generate_hash(content: str) -> str:
    """Generate a SHA-256 hash of the given content."""
    return hashlib.sha256(content.encode()).hexdigest()


def safe_filename(filename: str) -> str:
    """Sanitize a filename for safe storage."""
    return ''.join(c for c in filename if c.isalnum() or c in '._-')
''',
}


def main():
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