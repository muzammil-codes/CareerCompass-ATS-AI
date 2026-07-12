# Configuration Package

This directory contains the Django project configuration for CareerCompass+ATS AI.

## Purpose

The `config` package is responsible only for application configuration and startup.

It must never contain:

- Business logic
- Intelligence Engines
- AI processing
- Authentication logic
- Database models
- Services

Those responsibilities belong to later implementation chapters.

## Current Contents

- `__init__.py`
- `settings.py`
- `urls.py`
- `asgi.py`
- `wsgi.py`

## Future Evolution

Beginning with later implementation chapters (as defined in the Implementation Bible), the configuration may evolve into a modular settings package (for example, `config/settings/`) to better separate development, production, database, AI, and security configuration.

That evolution is planned and does not require changes to the architectural principles established in Chapter 1.