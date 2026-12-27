"""PreToolUse hook: blocks tool calls that touch real data or secrets.

Complements the deny rules in settings.json, which do not cover every path
(e.g. `grep -r` or Python subprocesses started via Bash).
Exit code 2 blocks the call; stderr is shown to Claude.
"""

from __future__ import annotations

import json
import re
import sys

PROTECTED = [
    re.compile(r"(^|[\\/\s\"'])data[\\/]raw([\\/\s\"']|$)"),
    re.compile(r"(^|[\\/\s\"'])\.env(?!\.example)(\.[\w-]+)?([\s\"']|$)"),
]


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    tool_input = payload.get("tool_input", {}) or {}
    candidates = [
        str(tool_input.get(key, ""))
        for key in ("file_path", "path", "pattern", "command", "glob")
    ]
    for text in candidates:
        for pattern in PROTECTED:
            if pattern.search(text):
                print(
                    "Blocked by guard_paths: data/raw/ and .env are off-limits. "
                    "Use tests/fixtures/, data/dummy/ or the aggregated profile instead.",
                    file=sys.stderr,
                )
                return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
