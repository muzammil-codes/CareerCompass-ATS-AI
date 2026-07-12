# Scripts

This directory contains project-level automation and maintenance utilities.

Chapter 1 establishes the development infrastructure only. The scripts contained here are intended to assist development, validation, and maintenance without implementing any application business functionality.

---

## Current Contents

```
scripts/

├── __init__.py
├── health_check.py
└── README.md
```

---

## Health Check

The `health_check.py` utility verifies the foundational project setup.

Current validation includes:

- Supported Python runtime
- Repository structure
- Required foundational files

It intentionally does **not** validate:

- Database schema
- Authentication
- Intelligence Engines
- AI Gateway
- Services
- Business logic

Those belong to later implementation chapters.

---

## Planned Future Utilities

Future chapters may introduce utilities including:

- bootstrap.py
- migrate.py
- seed.py
- cleanup.py
- backup.py
- dependency_check.py

These utilities are intentionally deferred.

---

## Engineering Rule

Development scripts exist to automate development tasks.

They must never become part of the application's runtime business logic.