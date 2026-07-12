# Services

The `services` directory is reserved for the business logic layer of CareerCompass+ATS AI.

## Purpose

Every Intelligence Engine will be implemented here.

Business rules must never be implemented inside Views or Templates.

## Planned Service Packages

Future chapters will introduce service packages including:

- authentication
- resume
- ats
- skills
- career
- learning
- placement
- industry
- reports
- analytics
- notifications

These packages are intentionally not implemented during Chapter 1.

## Design Principles

- Single Responsibility
- High Cohesion
- Low Coupling
- Testability
- Reusability
- Explainability

Each Intelligence Engine remains independently maintainable.

Services communicate through approved architectural interfaces rather than direct implementation dependencies.