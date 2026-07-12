# Configuration Package

The `config` package contains the Django project configuration for
CareerCompass+ATS AI.

Beginning with **Implementation Bible – Chapter 2**, the project adopts
a modular configuration architecture to improve maintainability,
environment isolation, and long-term scalability.

---

# Directory Structure

```
config/

├── __init__.py
├── README.md
├── settings.py          ← Compatibility shim
├── urls.py
├── asgi.py
├── wsgi.py
│
└── settings/
    ├── __init__.py
    ├── base.py
    ├── development.py
    ├── production.py
    ├── database.py
    ├── logging.py
    ├── security.py
    └── ai.py
```

---

# Configuration Responsibilities

## base.py

Contains configuration shared by every runtime environment.

Examples:

- installed applications
- middleware
- templates
- localization
- static files
- media files

---

## development.py

Development-specific configuration.

Examples:

- DEBUG
- development email backend
- development overrides

---

## production.py

Production-specific overrides.

This module currently contains only the configuration foundation required
by Chapter 2.

Production deployment is outside the scope of this chapter.

---

## database.py

Centralizes database configuration.

Current implementation:

- SQLite (development)

Prepared for future evolution:

- PostgreSQL (production)

No database models or migrations are introduced here.

---

## logging.py

Centralizes Django logging configuration.

Only logging configuration is defined.

Application logging behavior belongs to future implementation chapters.

---

## security.py

Contains security-related configuration shared across environments.

Examples include:

- HTTP-only cookies
- clickjacking protection
- content type protection

Future production hardening may extend this module.

---

## ai.py

Provides centralized AI configuration placeholders.

Current responsibilities:

- AI provider environment variables
- API key placeholders
- AI enable/disable flag

This module intentionally does **not** implement:

- AI Gateway
- Prompt execution
- Provider communication
- LLM integration
- Business AI logic

---

# Compatibility Layer

The existing `config/settings.py` file remains as a compatibility shim.

Its only responsibility is importing the active configuration from the
modular settings package.

This preserves compatibility with existing Django tooling while allowing
the project to evolve without architectural disruption.

Future chapters may remove the compatibility layer after the modular
configuration becomes the sole entry point.

---

# Engineering Rules

The configuration package must never contain:

- business logic
- Intelligence Engines
- service implementations
- authentication logic
- database models
- reusable infrastructure
- AI Gateway implementation

Configuration modules define **configuration only**.

---

# Architectural Alignment

This structure is fully aligned with:

- Engineering Bible
- Implementation Bible
- Engineering Charter

The modular configuration architecture improves maintainability without
changing the project's architectural responsibilities.