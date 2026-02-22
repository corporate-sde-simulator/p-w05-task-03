# PLATFORM-2915: Fix structured logging pipeline

**Status:** In Progress · **Priority:** High
**Sprint:** Sprint 27 · **Story Points:** 5
**Reporter:** Nisha Gupta (Observability Lead) · **Assignee:** You (Intern)
**Due:** End of sprint (Friday)
**Labels:** `backend`, `python`, `observability`, `logging`
**Task Type:** Bug Fix

---

## Description

Our structured logging pipeline converts raw log messages into JSON format with severity levels, timestamps, and context. Sanjay built this before being reassigned, but two critical bugs are causing log data loss and incorrect severity filtering in production.

The bugs are marked with `# BUG:` comments in the source code.

## Requirements

- Produce structured JSON logs with timestamp, level, message, and context fields
- Filter logs by minimum severity level (DEBUG < INFO < WARN < ERROR < FATAL)
- Sanitize log messages containing special characters
- Support log context enrichment (adding request_id, user_id, etc.)

## Acceptance Criteria

- [ ] Bug #1 fixed: Log level filtering compares strings alphabetically instead of numeric severity
- [ ] Bug #2 fixed: JSON output corrupted when message contains quotes or newlines (not escaped)
- [ ] All unit tests pass
