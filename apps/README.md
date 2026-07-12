# Apps

The `apps` directory contains Django applications responsible for the Presentation Layer and Application Layer of CareerCompass+ATS AI.

## Responsibilities

Each Django application is responsible only for:

- URLs
- Views
- Forms
- Admin configuration
- Django models (when introduced)
- HTTP request handling
- Template integration

Business logic must never be implemented inside Django apps.

## Business Logic

Business logic belongs exclusively in the `services/` directory.

Example:

```
apps/accounts/
    views.py

↓

services/authentication/
    registration_service.py
    authentication_service.py
```

## Planned Applications

Future implementation chapters will introduce applications such as:

- accounts
- dashboard
- compass
- administration
- api

These applications are intentionally absent during Chapter 1.

## Engineering Rule

Views coordinate.

Services decide.

Templates display.

Models persist.

This separation is mandatory throughout the project.