# Plugin and Marketplace Guide

## Why the repository has two manifests

The repository-level file:

```text
.claude-plugin/marketplace.json
```

is the catalog users add to Claude Code. It can publish one or more plugins.

The plugin-level file:

```text
plugins/veriatiana-claude-agent-development-kit/.claude-plugin/plugin.json
```

defines the identity and version of the individual plugin.

## Local development

```bash
claude --plugin-dir ./plugins/veriatiana-claude-agent-development-kit
```

Run `/reload-plugins` after editing agents or hooks.

## Local marketplace test

From Claude Code:

```text
/plugin marketplace add ./
/plugin install veriatiana-claude-agent-development-kit@veriatiana
```

## GitHub distribution

After publishing the repository:

```text
/plugin marketplace add <github-owner>/veriatiana-claude-agent-development-kit
/plugin install veriatiana-claude-agent-development-kit@veriatiana
```

## Validate before release

```bash
python scripts/validate_repository.py
claude plugin validate ./plugins/veriatiana-claude-agent-development-kit --strict
```

The Python validator checks repository structure and metadata. The Claude CLI command is the authoritative runtime validation and should be used before a public release.
