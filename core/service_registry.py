"""
Service Registry.

Central registry for all Intelligence Engine services.
Allows services to be looked up by name, enabling loose coupling.
"""

from typing import ClassVar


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

    def get(self, name: str) -> object | None:
        """Retrieve a service by name."""
        return self._services.get(name)

    def list_services(self) -> list:
        """List all registered service names."""
        return list(self._services.keys())

    def clear(self) -> None:
        """Clear all services (useful for testing)."""
        self._services.clear()
