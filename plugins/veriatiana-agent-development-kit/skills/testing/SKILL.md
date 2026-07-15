---
name: Testing Strategy
description: Design, run, or evaluate tests for a behavior change, bug fix, or regression. Use when implementation work requires evidence, when tests fail, or when coverage is uncertain.
argument-hint: "[behavior, file, or test target]"
---

# Testing strategy

Use `$ARGUMENTS` as the requested behavior or test scope.

## Procedure

1. Identify the externally observable behavior.
2. Find the smallest relevant existing test suite.
3. Cover the successful path, meaningful boundaries, and invalid inputs.
4. Reproduce a reported failure before fixing it when practical.
5. Prefer deterministic tests at a stable public boundary.
6. Run focused checks first, then broader checks when justified.

## Rules

- Never weaken an assertion merely to make the implementation pass.
- Do not remove a test without identifying the changed requirement.
- Keep fixtures minimal and explicit.
- Separate executed checks from recommended checks.

Return:

- test scope
- commands executed
- pass or fail result
- concise failure evidence
- uncovered risks
