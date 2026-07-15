---
name: Technical Documentation
description: Create or update technical documentation, onboarding material, architecture notes, usage guides, or repository instructions. Use when documentation must match real project behavior.
argument-hint: "[document or audience]"
---

# Technical documentation

Use `$ARGUMENTS` to identify the requested document, audience, or scope.

## Writing rules

- Start with purpose and audience.
- Prefer task-oriented headings.
- Use exact filenames, commands, and examples.
- Separate conceptual explanation from procedures.
- State prerequisites, assumptions, and limitations.
- Remove claims unsupported by the repository.
- Keep relative links portable.

## Validation

Before completion:

1. confirm referenced files exist
2. confirm commands are syntactically plausible
3. confirm examples match current behavior
4. confirm installation steps match current manifests

Return the updated documentation, a concise change summary, and unresolved gaps.
