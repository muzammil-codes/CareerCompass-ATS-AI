"""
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
