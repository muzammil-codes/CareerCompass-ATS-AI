"""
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