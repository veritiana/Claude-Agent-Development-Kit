# Security Policy

## Scope

This repository contains examples and templates. It is not a security boundary and should not be deployed without review.

## Reporting a vulnerability

Please report security concerns privately to the repository owner rather than opening a public issue.

Include:

- affected file or workflow
- realistic impact
- reproduction steps
- proposed mitigation, when known

## Security expectations

- Validate hook commands before enabling them.
- Apply least-privilege access to MCP servers and external tools.
- Do not store secrets in `CLAUDE.md`, skills, agent definitions, or committed configuration.
- Require human approval for destructive or high-impact operations.
- Treat generated code as untrusted until reviewed and tested.
