# Test Suite

## Purpose

This directory contains the automated test suite for CareerCompass+ATS AI.

Testing is considered part of the Definition of Done.

A feature is not complete until:

- Unit Tests
- Integration Tests
- Manual Verification
- Documentation

have all been completed.

---

## Chapter 1 Scope

Only project foundation testing is implemented.

Current tests verify:

- Repository structure
- Required files
- Django configuration
- Project initialization

Business functionality is intentionally excluded.

---

## Future Structure

```
tests/

resume/
ats/
skills/
career/
learning/
placement/
industry/
reports/

integration/

system/
```

Future implementation chapters will extend the test suite alongside each feature.

---

## Running Tests

```bash
pytest
```

or

```bash
python -m pytest
```

---

## Engineering Rule

Every implementation chapter expands the automated test suite.

Testing evolves together with the software.