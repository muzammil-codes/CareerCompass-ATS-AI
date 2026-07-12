# Accounts App

Django application for user authentication and profile management.

## Responsibilities

- Registration, login, logout
- Password change and reset
- Student profile creation and updates
- Session management
- User authorization (roles)

## Files (to be implemented)

- `views.py` – Thin views, delegating to services
- `urls.py` – URL routing
- `forms.py` – Validation forms
- `models.py` – StudentProfile (extends User)
- `admin.py` – Admin configuration
- `signals.py` – Auto-create StudentProfile
- `templates/` – HTML templates
- `tests/` – Unit tests