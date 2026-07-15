# Customization Guide

## Customize the project memory

Use the plugin's manual bootstrap skill to inspect a target repository and create or improve its root `CLAUDE.md`:

```text
/veriatiana-claude-agent-development-kit:project-bootstrap
```

Keep only durable rules. Temporary sprint instructions and one-off task details do not belong in persistent memory.

## Customize plugin skills

Fork the repository and edit files under:

```text
plugins/veriatiana-claude-agent-development-kit/skills/
```

A skill should state when it applies, what evidence it needs, what procedure it follows, and what output it returns.

## Customize subagents

Agent definitions live under `agents/`. Keep their scope bounded and use tool allowlists when the role should be read-only.

Plugin subagents do not support every project-level agent field. Validate changes with the current Claude Code CLI before publishing.

## Customize hooks conservatively

The bundled hook is intentionally non-mutating. Before adding another hook, confirm:

- runtime dependencies are documented
- execution is fast enough for its event
- failure behavior is understood
- paths use `${CLAUDE_PLUGIN_ROOT}` when referencing plugin files
- the hook cannot destroy or silently rewrite user data

## Change marketplace identity

Edit `.claude-plugin/marketplace.json` when changing the marketplace name or owner. Marketplace names are public identifiers and should remain stable after users install plugins from them.

## Version releases

The plugin uses an explicit semantic version in `plugin.json`. Bump that version whenever users should receive an update, and record the change in `CHANGELOG.md`.
