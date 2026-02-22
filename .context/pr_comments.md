# PR Review - Structured logging pipeline with log levels (by Sanjay)

## Reviewer: Nisha Gupta
---

**Overall:** Good foundation but critical bugs need fixing before merge.

### `logPipeline.py`

> **Bug #1:** Log level filtering compares strings alphabetically instead of by severity and DEBUG outranks ERROR
> This is the higher priority fix. Check the logic carefully and compare against the design doc.

### `logFormatter.py`

> **Bug #2:** Structured JSON output does not escape special characters in user-provided messages
> This is more subtle but will cause issues in production. Make sure to add a test case for this.

---

**Sanjay**
> Acknowledged. I have documented the issues for whoever picks this up.
