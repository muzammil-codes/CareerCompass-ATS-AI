"""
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
