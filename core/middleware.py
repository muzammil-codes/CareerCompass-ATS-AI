"""Custom Django middleware."""

import time

from django.http import HttpRequest, HttpResponse


class RequestLoggingMiddleware:
    """Log request details and execution time."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        """Process the request and log execution time."""
        start_time = time.time()
        response = self.get_response(request)
        _duration = time.time() - start_time  # Reserved for future logging
        # TODO: Add proper logging
        return response
