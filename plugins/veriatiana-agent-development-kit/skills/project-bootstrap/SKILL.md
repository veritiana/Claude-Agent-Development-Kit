---
name: Project Bootstrap
description: Inspect a repository and create or improve a concise root CLAUDE.md with durable architecture rules, repository navigation, verification commands, and a definition of done. Use only when the user explicitly asks to bootstrap or improve project instructions.
argument-hint: "[project constraints or preferred stack]"
disable-model-invocation: true
---

# Bootstrap project instructions

Create or improve the current repository's root `CLAUDE.md`. Treat `$ARGUMENTS` as additional constraints.

## Safety

- Read an existing `CLAUDE.md` before proposing changes.
- Do not overwrite established rules without showing the conflict.
- Do not copy generic rules that cannot be verified from the repository.
- Keep temporary task details out of persistent instructions.

## Procedure

1. Map the repository entry points, architecture, tests, and common commands.
2. Identify durable rules that apply across many tasks.
3. Distinguish facts from recommendations and assumptions.
4. Draft a concise `CLAUDE.md` using the bundled template as a guide.
5. Ask for clarification only when a missing decision materially changes the rules.
6. Validate every referenced path and command that can be checked locally.

Template: [templates/CLAUDE.md.template](templates/CLAUDE.md.template)

Return the proposed or updated file and list any rules that still need human confirmation.
