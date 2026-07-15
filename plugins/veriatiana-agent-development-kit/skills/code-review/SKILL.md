---
name: Code Review
description: Review a pull request, patch, commit, diff, or changed file for correctness, regression risk, security, maintainability, and missing tests. Use when the user asks for a code review or merge recommendation.
argument-hint: "[optional scope or acceptance criteria]"
---

# Code review

Review the requested scope or the current changes. Treat `$ARGUMENTS` as additional scope or acceptance criteria.

## Procedure

1. Identify the intended behavior and authoritative requirements.
2. Inspect the relevant diff, implementation, tests, and configuration.
3. Check correctness before style.
4. Look for regressions, unsafe assumptions, missing validation, security issues, and dead paths.
5. Distinguish tests that were executed from tests that are only recommended.
6. Separate blocking findings from optional improvements.

## Finding format

For each finding include:

- severity: critical, high, medium, or low
- exact file and location
- concrete failure mode
- why it matters
- targeted correction

Return, in order:

1. blocking findings
2. non-blocking findings
3. test gaps
4. merge recommendation

Do not praise routine work. Do not report a test as passing unless it was executed.
