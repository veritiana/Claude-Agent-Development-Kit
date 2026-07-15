#!/usr/bin/env python3
"""Validate the repository's marketplace and plugin structure."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "veriatiana-claude-agent-development-kit"


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        value = json.load(handle)
    if not isinstance(value, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return value


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{path} is missing YAML frontmatter")

    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError(f"{path} has unterminated YAML frontmatter") from exc

    fields: dict[str, str] = {}
    for line in lines[1:end]:
        if not line.strip() or line.startswith(" ") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip()
    return fields


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate() -> None:
    marketplace_path = ROOT / ".claude-plugin" / "marketplace.json"
    plugin_path = PLUGIN / ".claude-plugin" / "plugin.json"
    hooks_path = PLUGIN / "hooks" / "hooks.json"

    marketplace = load_json(marketplace_path)
    plugin = load_json(plugin_path)
    hooks = load_json(hooks_path)

    require(marketplace.get("name") == "veriatiana", "Unexpected marketplace name")
    require(isinstance(marketplace.get("plugins"), list), "Marketplace plugins must be a list")
    require(len(marketplace["plugins"]) == 1, "Expected exactly one marketplace plugin")

    entry = marketplace["plugins"][0]
    require(entry.get("name") == plugin.get("name"), "Marketplace and plugin names differ")
    require(entry.get("source") == "./plugins/veriatiana-claude-agent-development-kit", "Unexpected plugin source")
    require(plugin.get("version") == "0.2.0", "Unexpected plugin version")

    require((ROOT / "CLAUDE.md").is_file(), "Root CLAUDE.md is missing")
    require(not (ROOT / ".claude" / "CLAUDE.md").exists(), "Duplicate .claude/CLAUDE.md must not exist")
    require((ROOT / "example-project" / "CLAUDE.md").is_file(), "Nested example CLAUDE.md is missing")

    skill_paths = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
    require(len(skill_paths) >= 5, "Expected at least five plugin skills")
    for path in skill_paths:
        fields = parse_frontmatter(path)
        require(bool(fields.get("description")), f"{path} needs a description")

    agent_paths = sorted((PLUGIN / "agents").glob("*.md"))
    require(len(agent_paths) == 3, "Expected three plugin agents")
    for path in agent_paths:
        fields = parse_frontmatter(path)
        require(bool(fields.get("name")), f"{path} needs a name")
        require(bool(fields.get("description")), f"{path} needs a description")

    require("hooks" in hooks and "PostToolUse" in hooks["hooks"], "PostToolUse hook is missing")
    require((PLUGIN / "scripts" / "check_conflict_markers.py").is_file(), "Hook script is missing")


if __name__ == "__main__":
    validate()
    print("Repository structure validation passed.")
