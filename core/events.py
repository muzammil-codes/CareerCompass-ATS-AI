"""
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