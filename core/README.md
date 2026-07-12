# Core

The `core` directory is reserved for shared infrastructure.

No business functionality is implemented during Chapter 1.

## Planned Responsibilities

Future implementation chapters will introduce shared infrastructure including:

- Base Intelligence Engine
- Confidence utilities
- Event publishing
- Logging helpers
- Validators
- Constants
- Shared exceptions
- Middleware
- Permissions
- Storage helpers

## Engineering Rule

Anything reused across multiple Intelligence Engines belongs in `core`.

Nothing inside `core` may depend upon an individual Intelligence Engine.

Shared infrastructure must remain generic.