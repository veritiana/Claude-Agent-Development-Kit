---
name: Verify Change
description: Verify a completed code or configuration change with focused tests, broader checks when justified, and an evidence-based final report. Use when the user explicitly asks to verify work before completion.
argument-hint: "[changed feature or file scope]"
disable-model-invocation: true
---

# Verify a change

Verify `$ARGUMENTS`, or the current change when no scope is supplied.

1. Inspect the changed files and intended behavior.
2. Discover project-specific commands from `CLAUDE.md`, README files, manifests, and CI configuration.
3. Run the smallest relevant check first.
4. Run broader checks only when they add useful confidence.
5. Inspect failures rather than hiding them.
6. Report anything that could not be verified.

Return:

- changed behavior examined
- commands executed
- results
- failure evidence or warnings
- unverified areas
- final confidence level
