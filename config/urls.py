"""
CareerCompass+ATS AI.

Root URL Configuration.

Chapter:
    Implementation Bible - Chapter 1
Batch:
    Batch 2B - Django Foundation

This module intentionally exposes only the Django administration
interface. Project-specific URL routing will be introduced in
later implementation chapters.
"""

from __future__ import annotations

from django.contrib import admin
from django.http import HttpRequest, HttpResponse
from django.urls import path


def health_check(_: HttpRequest) -> HttpResponse:
    """
    Lightweight application health endpoint.

    Purpose:
        Confirms that the Django project has started correctly.

    This endpoint intentionally contains no business logic and
    does not represent an application feature.
    """
    return HttpResponse(
        "CareerCompass+ATS AI - Django Foundation OK",
        content_type="text/plain",
    )


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", health_check, name="health_check"),
]
