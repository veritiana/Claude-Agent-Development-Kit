# How It Works

## Example request

Assume a developer asks:

> Add task priorities to the example project and verify the change.

## Step 1: Load durable rules

Claude reads the root `CLAUDE.md`. When working in `example-project/`, it also applies that directory's narrower `CLAUDE.md` rules.

## Step 2: Activate task knowledge

The testing skill becomes relevant because the request changes behavior and requires regression evidence. The user can invoke it directly:

```text
/veriatiana-claude-agent-development-kit:testing task priorities
```

## Step 3: Delegate exploration

The plugin explorer maps the public API, implementation, and tests without modifying files. The main agent receives a concise repository map rather than every exploratory detail.

## Step 4: Implement the smallest complete change

The main agent updates the stable public boundary and adds focused tests.

## Step 5: Run deterministic checks

The test suite verifies behavior. Separately, the plugin PostToolUse hook checks edited text files for unresolved merge-conflict markers.

## Step 6: Independent review

The code-reviewer subagent checks the patch against the request and repository rules without rewriting it.

## Step 7: Return evidence

The final result reports changed files, commands executed, results, important decisions, and remaining uncertainty.

## Why the separation matters

Persistent rules remain concise, task procedures load only when relevant, guardrails stay deterministic, delegated work remains bounded, and the complete capability can be installed as a versioned plugin.
