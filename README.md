# CareerCompass+ATS AI

## AI-Powered Career Intelligence Platform

---

## Overview

CareerCompass+ATS AI is a modular, enterprise-style Career Intelligence Platform developed as a final-year engineering project.

The project combines deterministic intelligence, natural language processing, explainable AI, and structured software engineering to provide personalized career guidance, resume intelligence, ATS analysis, skill gap analysis, learning roadmaps, placement readiness evaluation, and professional reporting.

The project follows a documentation-first engineering approach.

---

## Project Philosophy

The project is governed by three primary documents.

### Engineering Bible

Defines:

- System Architecture
- Engineering Philosophy
- Intelligence Engine Design
- Long-Term Evolution
- Architectural Constraints

### Implementation Bible

Defines:

- Development Strategy
- Folder Structure
- Coding Standards
- Database Design
- Service Organization
- Implementation Workflow

### Engineering Charter

Defines:

- Governance Rules
- Architecture Compliance
- Definition of Done
- Development Quality Standards

---

## Development Philosophy

The project follows the principle:

> Design First. Build Second. Optimize Third. Scale Fourth.

Every feature is implemented vertically.

```
Database
    ↓
Backend
    ↓
Frontend
    ↓
Testing
    ↓
Documentation
```

No feature is considered complete until all stages have been completed.

---

## Official Technology Stack

### Backend

- Python 3.11
- Django 5.x

### Frontend

- HTML5
- CSS3
- Bootstrap 5
- JavaScript (ES6)

### Database

Development

- SQLite

Future

- PostgreSQL

### Artificial Intelligence

Hybrid AI

- Rule-Based Intelligence
- spaCy
- RapidFuzz
- TF-IDF
- Cosine Similarity
- Gemini API

---

## Repository Status

Current Stage

```
Implementation Bible

Chapter 1

Repository Foundation
```

Only the project foundation is established.

Business functionality is intentionally absent.

---

## Planned Intelligence Engines

- Resume Intelligence
- ATS Intelligence
- Skill Intelligence
- Career Intelligence
- Learning Intelligence
- Placement Intelligence
- Industry Intelligence
- Report Intelligence

These engines will be implemented in later chapters.

---

## Development Workflow

```
Planning

↓

Architecture

↓

Implementation

↓

Testing

↓

Documentation

↓

Compliance Review
```

---

## Project Structure

The repository will evolve into the following professional structure.

```
CareerCompass-ATS-AI/

config/
apps/
services/
core/
ai/

docs/
tests/

templates/
static/
media/

scripts/
logs/
backups/
```

This structure supports long-term scalability while maintaining strict separation of responsibilities.

---

## Engineering Principles

- Architecture before implementation.
- Business logic belongs in Services.
- Views coordinate requests.
- Templates present data.
- Models persist data.
- AI requests must pass through the AI Gateway.
- Reusable functionality belongs in shared infrastructure.
- Every Intelligence Engine remains independent.

---

## Getting Started

### Clone

```bash
git clone <repository-url>
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements-dev.txt
```

---

## Configuration

Copy

```
.env.example
```

to

```
.env
```

Then update the values according to your local environment.

---

## Current Repository Scope

Implemented

- Repository foundation
- Dependency management
- Environment template
- Git configuration
- Project documentation

Not Yet Implemented

- Django Project
- Authentication
- Database
- Resume Intelligence
- ATS Intelligence
- AI Gateway
- Core Engine Framework
- User Context Manager
- Service Registry
- Business Services

---

## Version

Version: 1.0

Implementation Status:

```
Chapter 1
Repository Foundation
```

---

## License

This project is licensed under the MIT License.

## Development Tools

This project uses the following tools to maintain code quality:

- **Black** – Code formatter (enforces PEP 8)
- **Ruff** – Fast linter (replaces Flake8, isort, etc.)
- **isort** – Import sorting (compatible with Black)
- **pre-commit** – Git hooks to run checks automatically

### Install Pre-commit Hooks

After setting up the environment, run:

```bash
pre-commit install