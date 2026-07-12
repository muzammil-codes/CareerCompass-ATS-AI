"""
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