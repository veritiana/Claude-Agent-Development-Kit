# Example Project Instructions

## Scope

This directory is a minimal Python example. Keep it dependency-free and easy to read.

## Rules

- Support Python 3.11 or newer.
- Use `unittest` for tests.
- Preserve the public `TaskTracker` API unless the task explicitly changes it.
- Raise `ValueError` for invalid user input.
- Do not expose internal mutable task state directly.
- Add tests for every behavior change.

## Verification

Run:

```bash
python -m unittest discover -s example-project/tests -p "test_*.py"
```
