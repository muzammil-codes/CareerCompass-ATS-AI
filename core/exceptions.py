"""Base exceptions for the project."""


class CareerCompassError(Exception):
    """Base exception for all project errors."""


class ConfigurationError(CareerCompassError):
    """Raised when configuration is invalid."""


class ValidationError(CareerCompassError):
    """Raised when input validation fails."""


class EngineError(CareerCompassError):
    """Base exception for Intelligence Engine errors."""


class ResumeParserError(EngineError):
    """Raised when resume parsing fails."""


class ATSCalculationError(EngineError):
    """Raised when ATS scoring fails."""


class AIServiceError(CareerCompassError):
    """Raised when AI service communication fails."""
