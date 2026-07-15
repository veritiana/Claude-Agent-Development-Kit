# The five-layer model

## Memory

Use a project `CLAUDE.md` for durable facts, constraints, architecture boundaries, repository navigation, and verification commands.

## Knowledge

Use skills for reusable task-specific procedures and reference material that should load only when relevant.

## Guardrails

Use hooks for deterministic checks around lifecycle events. Prefer non-mutating checks and make requirements explicit.

## Delegation

Use subagents for bounded work that benefits from isolated context, independent review, or specialization.

## Distribution

Package stable skills, agents, hooks, and related resources as a versioned plugin and publish it through a marketplace.
