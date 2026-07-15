# Changelog

All notable changes to this project are documented here.

## 0.2.0 - Installable plugin and marketplace

- removed the duplicate `.claude/CLAUDE.md`
- established the root `CLAUDE.md` as the single repository-wide instruction source
- added a repository marketplace manifest
- added an installable `veriatiana-claude-agent-development-kit` plugin manifest
- migrated skills to plugin format with YAML frontmatter
- migrated subagents to plugin format with tool restrictions and turn limits
- added a safe PostToolUse merge-conflict marker guardrail
- added a manual project bootstrap skill
- added repository structure validation
- updated documentation and CI for the plugin architecture

## 0.1.0 - Initial starter kit

- added the five-layer agent development model
- added root and nested `CLAUDE.md` examples
- added code review, testing, and documentation guidance
- added explorer, test runner, and code reviewer examples
- added a dependency-free Python example project with tests
