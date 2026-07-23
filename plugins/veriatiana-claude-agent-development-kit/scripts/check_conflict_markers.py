#!/usr/bin/env python3
"""Report unresolved merge-conflict markers after a Write or Edit tool call."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

MAX_FILE_SIZE = 2_000_000
START_MARKER = "<<<<<<<"
END_MARKER = ">>>>>>>"


def read_payload() -> dict[str, Any]:
    try:
        value = json.load(sys.stdin)
    except (json.JSONDecodeError, OSError):
        return {}
    return value if isinstance(value, dict) else {}


def emit_warning(path: Path) -> None:
    output = {
        "hookSpecificOutput": {
            "hookEventName": "PostToolUse",
            "additionalContext": (
                f"Guardrail warning: {path} still contains unresolved merge-conflict "
                "markers. Inspect and resolve them before considering the change complete."
            ),
        }
    }
    print(json.dumps(output))


def main() -> int:
    payload = read_payload()
    tool_input = payload.get("tool_input")
    if not isinstance(tool_input, dict):
        return 0

    raw_path = tool_input.get("file_path")
    if not isinstance(raw_path, str) or not raw_path.strip():
        return 0

    path = Path(raw_path)

    try:
        if not path.is_file() or path.stat().st_size > MAX_FILE_SIZE:
            return 0
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return 0

    if START_MARKER in content and END_MARKER in content:
        emit_warning(path)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
