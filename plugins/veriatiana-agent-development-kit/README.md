# Veriatiana Claude Agent Development Kit

An installable Claude Code plugin that turns the five-layer model into a practical workflow.

## Included components

### Skills

- `/veriatiana-claude-agent-development-kit:code-review`
- `/veriatiana-claude-agent-development-kit:testing`
- `/veriatiana-claude-agent-development-kit:documentation`
- `/veriatiana-claude-agent-development-kit:project-bootstrap`
- `/veriatiana-claude-agent-development-kit:verify-change`

`project-bootstrap` and `verify-change` are manual-only workflows. Claude does not invoke them automatically.

### Subagents

- `veriatiana-claude-agent-development-kit:explorer`
- `veriatiana-claude-agent-development-kit:code-reviewer`
- `veriatiana-claude-agent-development-kit:test-runner`

The first two are read-only. The test runner can execute commands but is instructed not to modify product code.

### Hook

After a successful `Write` or `Edit`, a non-mutating hook checks the affected text file for unresolved merge-conflict markers. It reports a warning to Claude and does not modify the file.

The hook requires a `python` command that runs Python 3.11 or newer.

## Local test

From the repository root:

```bash
claude --plugin-dir ./plugins/veriatiana-claude-agent-development-kit
```

Inside Claude Code, try:

```text
/veriatiana-claude-agent-development-kit:project-bootstrap
```

Use `/reload-plugins` after changing agents or hooks.

## Validation

```bash
claude plugin validate ./plugins/veriatiana-claude-agent-development-kit --strict
```

This plugin is a community project by Veriatiana and is not an official Anthropic plugin.
