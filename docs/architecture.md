# Architecture

## Overview

The repository contains two related but separate products:

1. a reference repository explaining the five-layer model
2. an installable Claude Code plugin published through the repository marketplace

The installable plugin is self-contained under `plugins/veriatiana-claude-agent-development-kit/`. Claude Code copies that directory into its plugin cache during installation, so it must not depend on files outside that directory.

## 1. Memory layer

A project `CLAUDE.md` contains durable rules that should influence many tasks: architecture boundaries, naming conventions, repository navigation, verification commands, and completion criteria.

This repository has one root `CLAUDE.md`. The earlier duplicate `.claude/CLAUDE.md` was removed. The nested `example-project/CLAUDE.md` remains because it defines narrower rules for that specific codebase.

## 2. Knowledge layer

Skills provide focused expertise only when a task requires it. Each plugin skill lives in its own directory with a `SKILL.md` entrypoint and YAML frontmatter describing when it applies.

## 3. Guardrail layer

The plugin bundles a PostToolUse command hook. After `Write` or `Edit`, it performs a non-mutating check for unresolved merge-conflict markers.

Hooks enforce mechanical rules. They should remain fast, predictable, and explicit about runtime requirements.

## 4. Delegation layer

Plugin subagents receive bounded tasks with separate context. Read-only tool allowlists constrain exploration and review. The test runner has Bash access for executing checks but is instructed not to modify product code.

## 5. Distribution layer

The repository root contains `.claude-plugin/marketplace.json`. It publishes the plugin from `plugins/veriatiana-claude-agent-development-kit/`, which contains its own `.claude-plugin/plugin.json` manifest.

This separation allows one marketplace repository to publish additional plugins later without changing the internal structure of the existing plugin.

## External systems

MCP servers and agent teams are intentionally not configured by default. They can add substantial permissions, network access, and operational complexity. Add them only when a concrete use case and trust model exist.
