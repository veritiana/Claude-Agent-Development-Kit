# Veriatiana Claude Agent Development Kit - Repository Instructions

## Purpose

This repository is both:

1. an installable Claude Code marketplace containing the Veriatiana Agent Development Kit plugin
2. a reference implementation explaining the layered agent-development model

Preserve educational clarity, keep examples executable, and keep the installable plugin synchronized with the documentation.

## Architecture boundaries

The repository separates concerns deliberately:

- `CLAUDE.md` contains durable repository-wide rules
- `plugins/veriatiana-claude-agent-development-kit/skills/` contains task-specific procedures
- `plugins/veriatiana-claude-agent-development-kit/agents/` contains bounded delegated roles
- `plugins/veriatiana-claude-agent-development-kit/hooks/` contains deterministic automation
- `.claude-plugin/marketplace.json` publishes the plugin from this repository
- `example-project/` is an executable demonstration, not part of the installed plugin

Do not recreate the removed `.claude/CLAUDE.md`. The root `CLAUDE.md` is the single repository-level instruction file.

## Decision rules

- Put durable repository behavior in this file.
- Put reusable task expertise in a skill.
- Put mechanical enforcement in a hook.
- Use a subagent only when isolation or specialization improves the result.
- Keep plugin files self-contained; installed plugins cannot depend on files outside their plugin directory.
- Do not add a dependency to the example project unless the task explicitly requires it.

## Working rules

1. Read authoritative files before modifying them.
2. Prefer the smallest change that fully solves the request.
3. Do not invent requirements that are not documented.
4. Keep the README, plugin manifest, marketplace entry, and changelog synchronized.
5. Do not weaken tests to make an implementation pass.
6. State assumptions and unverified behavior explicitly.

## Code conventions

- Python code must support Python 3.11 or newer.
- Use standard-library functionality unless a dependency is justified.
- Public functions require type hints and concise docstrings.
- Tests use `unittest`.
- Hook scripts must be non-mutating unless their behavior is explicitly documented.

## Verification

Before considering a change complete:

1. run `python scripts/validate_repository.py`
2. run `python -m unittest discover -s example-project/tests -p "test_*.py"`
3. inspect the generated plugin and marketplace JSON
4. confirm documentation matches the repository structure
5. run `claude plugin validate ./plugins/veriatiana-claude-agent-development-kit --strict` when Claude Code is available

## Completion standard

A task is complete only when the requested behavior exists, relevant checks pass, no unrelated behavior changed, and remaining uncertainty is disclosed.
