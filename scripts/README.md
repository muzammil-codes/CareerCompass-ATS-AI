# Scripts

This directory contains project-level automation and maintenance utilities.

Chapter 2 introduces several new utilities to support the standardized development environment.

---

## Current Contents
scripts/

├── init.py
├── health_check.py
├── bootstrap.py
├── environment_validator.py
├── dependency_validator.py
└── README.md

---

## Health Check

`health_check.py` performs a comprehensive validation of the project:

- Python version
- Directory structure
- Required files
- Environment configuration
- Dependency installation

Run it with:

```bash
python scripts/health_check.py