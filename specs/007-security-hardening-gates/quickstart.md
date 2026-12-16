# Quickstart Validation Guide: Security Hardening and Quality Gates (Semana 5)

**Branch**: `007-security-hardening-gates` | **Date**: 2026-12-15

## Overview
This guide documents runnable validation scenarios for verifying security hardening, guardrails, API validation gates, and quality thresholds in IncidentOps.

## Prerequisites
1. Python 3.11+ with `uv` package manager installed.
2. Docker & Docker Compose (for isolated `db-eval` container).

## 1. Run Offline Security & Unit Tests
Execute pytest test suites offline to verify security gates, guardrails, and duplicate detection:
```bash
uv run pytest -v tests/test_week5_security_edd.py tests/test_week5_quality_coverage.py tests/test_week5_spec_007.py
```

## 2. Run Ruff Static Security Analysis
Inspect codebase with Ruff security linter (`--select S`):
```bash
uv run ruff check --select S src/
```

## 3. Run Test Coverage Verification
Verify that test coverage across domain and application layers meets or exceeds 80%:
```bash
uv run pytest --cov=src/domain --cov=src/application --cov-report=term-missing --cov-fail-under=80
```

## 4. Validate Docker Compose Configuration
Verify docker-compose configuration syntax and structure:
```bash
docker compose config -q
```
