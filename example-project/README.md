# Example Project

This directory contains a small dependency-free Python task tracker.

Its purpose is to demonstrate how the agent kit can be applied to a real, testable codebase without distracting framework complexity.

## Behavior

The project supports:

- adding a task
- rejecting empty titles
- rejecting duplicate titles case-insensitively
- completing an existing task
- listing tasks

## Run tests

From the repository root:

```bash
python -m unittest discover -s example-project/tests -p "test_*.py"
```

## Suggested agent exercise

Ask the agent to add task priorities while following this sequence:

1. inspect the local `CLAUDE.md`
2. use the testing skill
3. ask the explorer subagent to map the code
4. implement priorities
5. run tests
6. ask the code-reviewer subagent to review the change

This demonstrates memory, knowledge, delegation, and verification in one small task.
