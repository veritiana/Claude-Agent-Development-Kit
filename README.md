# Veriatiana Claude Agent Development Kit

<p align="center">
  <img src="docs/images/agent-development-kit.png"
       alt="Veriatiana Claude Agent Development Kit"
       width="100%">
</p>

<p align="center">
  <strong>A practical reference implementation in the Veritiana AI Architecture Patterns series.</strong>
</p>

<p align="center">
  <a href="https://veritiana.com">veritiana.com</a>
</p>

The Veriatiana Claude Agent Development Kit is a practical, opinionated starter repository and installable **Claude Code plugin** for building reliable AI-assisted development workflows.

It is designed as an educational architecture reference, not as a claim that there is only one correct way to structure Claude Code projects.

The kit demonstrates how persistent instructions, reusable skills, deterministic hooks, delegated subagents, and plugin packaging can be separated into clear architectural layers.

> This is a community project by **Veriatiana**. It is not an official Anthropic project.

---

## Part of the Veritiana AI Architecture Patterns Series

This repository is part of a broader educational path focused on practical AI systems architecture.

```text
Claude Agent Development Kit
        ↓
Claude Chief of Staff
        ↓
AI Agent Patterns
        ↓
AI Integration Patterns
        ↓
AI Architecture Patterns
        ↓
AI Systems Playground
```

The Agent Development Kit provides the reusable development foundation.

The other projects show how these ideas are applied in complete AI systems, integrations, architecture patterns, and measurable experiments.

This repository answers a specific architectural question:

> How should Claude Code behavior be separated into persistent rules, reusable knowledge, deterministic automation, delegated work, and distributable capabilities?

---

## Architecture model

The kit separates agent behavior into five layers:

1. **CLAUDE.md** — durable project rules and persistent context
2. **Skills** — reusable, task-specific knowledge loaded on demand
3. **Hooks** — deterministic guardrails and workflow automation
4. **Subagents** — delegated work in isolated contexts
5. **Plugins** — packaging and distribution across projects and teams

```text
Persistent rules
      ↓
Task-specific skills
      ↓
Deterministic hooks
      ↓
Delegated subagents
      ↓
Reusable plugin distribution
```

The goal is to avoid placing every instruction, workflow, tool, and responsibility into one oversized prompt.

---

## AI Architecture Patterns represented

This repository demonstrates several reusable architecture patterns.

### Persistent context

Stable project rules live in `CLAUDE.md` and remain separate from task-specific instructions.

### On-demand knowledge

Skills load only when relevant, reducing unnecessary context and keeping workflows modular.

### Deterministic guardrails

Hooks handle mechanical checks without requiring another model decision.

### Delegation

Subagents receive bounded responsibilities, tools, permissions, and context.

### Plugin distribution

Reusable capabilities are packaged so they can be installed across repositories and teams.

### Human oversight

High-impact changes remain reviewable and important results should include evidence.

These patterns will later be explored independently in the wider Veritiana AI Architecture Patterns series.

---

## Visual overview

The infographic is stored at:

```text
docs/images/agent-development-kit.png
```

---

## What changed in version 0.2.0

The repository is now both a reference project and a real Claude Code marketplace:

- the duplicate `.claude/CLAUDE.md` was removed,
- the root `CLAUDE.md` is the single source of repository-wide instructions,
- a valid plugin manifest was added,
- a marketplace catalog was added,
- skills now use Claude Code YAML frontmatter,
- subagents now include names, descriptions, tool restrictions, and turn limits,
- a safe, non-mutating `PostToolUse` guardrail was added,
- repository validation was added to CI.

---

## Repository structure

```text
veriatiana-claude-agent-development-kit/
├── README.md
├── CLAUDE.md
├── LICENSE
├── .claude-plugin/
│   └── marketplace.json
├── plugins/
│   └── veriatiana-claude-agent-development-kit/
│       ├── .claude-plugin/
│       │   └── plugin.json
│       ├── README.md
│       ├── skills/
│       │   ├── code-review/SKILL.md
│       │   ├── testing/SKILL.md
│       │   ├── documentation/SKILL.md
│       │   ├── project-bootstrap/SKILL.md
│       │   └── verify-change/SKILL.md
│       ├── agents/
│       │   ├── explorer.md
│       │   ├── code-reviewer.md
│       │   └── test-runner.md
│       ├── hooks/hooks.json
│       ├── scripts/check_conflict_markers.py
│       └── references/layer-model.md
├── example-project/
│   ├── CLAUDE.md
│   ├── README.md
│   ├── src/task_tracker.py
│   └── tests/test_task_tracker.py
├── docs/
└── scripts/validate_repository.py
```

The `example-project/` directory is not part of the installed plugin. It is a small codebase for demonstrating the workflow.

---

## Install from this repository locally

Clone or extract the repository, then start Claude Code with the plugin directory:

```bash
claude --plugin-dir ./plugins/veriatiana-claude-agent-development-kit
```

Claude Code also accepts a plugin ZIP on supported versions:

```bash
claude --plugin-dir ./veriatiana-claude-agent-development-kit-plugin.zip
```

---

## Publish and install through GitHub

After uploading the repository to GitHub, replace `<github-owner>` with your account or organization name.

Add the marketplace:

```text
/plugin marketplace add <github-owner>/veriatiana-claude-agent-development-kit
```

Install the plugin:

```text
/plugin install veriatiana-claude-agent-development-kit@veriatiana
```

Update the marketplace later with:

```text
/plugin marketplace update veriatiana
```

---

## Available skills

| Skill | Purpose | Invocation |
|---|---|---|
| Code review | Finds concrete defects, regressions, security risks, and test gaps | `/veriatiana-claude-agent-development-kit:code-review` |
| Testing | Designs or runs focused, evidence-based tests | `/veriatiana-claude-agent-development-kit:testing` |
| Documentation | Creates documentation grounded in repository behavior | `/veriatiana-claude-agent-development-kit:documentation` |
| Project bootstrap | Builds or improves a concise project `CLAUDE.md` | `/veriatiana-claude-agent-development-kit:project-bootstrap` |
| Verify change | Runs focused verification and reports remaining uncertainty | `/veriatiana-claude-agent-development-kit:verify-change` |

---

## Available subagents

- `explorer` maps relevant files and flow without modifying them,
- `code-reviewer` performs an independent read-only review,
- `test-runner` executes relevant checks and reports failure evidence.

Plugin subagents appear under the plugin namespace in Claude Code.

---

## Guardrail behavior

The bundled `PostToolUse` hook runs after a successful `Write` or `Edit` operation.

It checks the affected UTF-8 text file for unresolved merge-conflict markers and adds a warning to Claude when it finds them.

The hook:

- does not modify files,
- ignores binary and large files,
- exits successfully when no issue is found,
- requires Python 3.11 or newer through the `python` command.

Review all plugin hooks before enabling third-party plugins.

---

## Try the complete workflow

Open the repository in Claude Code with the plugin loaded and ask:

> Add task priorities to the example project and verify the change.

A disciplined flow is:

1. read the root and `example-project/CLAUDE.md` rules,
2. invoke the testing skill,
3. delegate code mapping to the explorer,
4. implement the smallest complete change,
5. run the example tests,
6. delegate independent review to the code reviewer,
7. return evidence and remaining risks.

---

## Validation

Repository validation:

```bash
python scripts/validate_repository.py
```

Example tests:

```bash
python -m unittest discover -s example-project/tests -p "test_*.py"
```

Official Claude Code validation when the CLI is installed:

```bash
claude plugin validate ./plugins/veriatiana-claude-agent-development-kit --strict
```

---

## Educational purpose

This project is designed to be studied, modified, and reused.

It is useful for:

- AI developers,
- software architects,
- solution architects,
- technical leads,
- developers learning Claude Code,
- teams standardizing AI-assisted development workflows,
- organizations evaluating plugin-based agent architecture.

The goal is not to hide behavior behind a large framework.

The goal is to make every layer explicit and understandable.

---

## Design principles

- persistent context stays small,
- task knowledge loads on demand,
- mechanical checks are deterministic,
- delegated work has a bounded purpose,
- important results include evidence,
- human review remains part of high-impact decisions,
- architecture should remain understandable before it becomes complex.

---

## Where the series goes next

### Claude Chief of Staff

A complete read-only AI assistant that connects Gmail, Google Calendar, and Google Tasks to generate a structured daily briefing.

### AI Agent Patterns

Isolated implementations of:

- Router,
- Planner,
- Tool Selection,
- Reflection,
- Critic,
- Memory,
- Parallel Execution,
- Human Approval,
- Self-Evaluation,
- Fallback and Recovery.

### AI Integration Patterns

Practical examples of:

- REST,
- MCP,
- Webhooks,
- Event Bus,
- Queue,
- OAuth,
- GitHub,
- Slack,
- Gmail.

### AI Architecture Patterns

Complete reference architectures for:

- Single Model,
- Structured Output,
- Tool Calling,
- Workflow,
- RAG,
- Memory,
- MCP,
- Multi-Agent,
- Observability,
- AI Gateway,
- Evaluation,
- Production Reference Architecture.

### AI Systems Playground

A measurable environment where architectural modules can be enabled, disabled, and compared by:

- quality,
- latency,
- model calls,
- tool calls,
- tokens,
- cost,
- retries,
- validation failures,
- trace data.

---

## Documentation

- [Architecture](docs/architecture.md)
- [How it works](docs/how-it-works.md)
- [Customization](docs/customization.md)
- [Plugin and marketplace guide](docs/plugin-and-marketplace.md)

---

## Veriatiana

Veriatiana develops open educational reference implementations for practical AI systems architecture.

The focus is on:

- understandable system design,
- explicit trade-offs,
- safe integrations,
- measurable execution,
- production-aware architecture.

Website: [veritiana.com](https://veritiana.com)

---

## License

Released under the [MIT License](LICENSE).
