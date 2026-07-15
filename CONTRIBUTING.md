# Contributing

Thank you for helping improve the Veriatiana Agent Development Kit.

## Contribution goals

Useful contributions should make the repository:

- easier to understand
- safer to adapt
- more practical in real projects
- more accurate relative to current tooling

## Before opening a pull request

1. Keep the change focused.
2. Update documentation when behavior changes.
3. Run the example test suite.
4. Explain which layer the change affects.
5. State assumptions and compatibility limits.

## Test command

```bash
python -m unittest discover -s example-project/tests -p "test_*.py"
```

## Documentation changes

Use relative links and verify that referenced files exist.

## Hook contributions

Hook examples must be non-destructive by default and clearly marked when their schema requires validation against current official documentation.

## Conduct

Be specific, constructive, and evidence-based. Review ideas rather than people.
