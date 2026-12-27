"""PostToolUse hook: formats and lints Python files after Write/Edit.

Remaining lint findings are written to stderr with exit code 2 so that
Claude sees them and can fix them in the next step.
"""

from __future__ import annotations

import json
import subprocess
import sys


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    file_path = str((payload.get("tool_input") or {}).get("file_path", ""))
    if not file_path.endswith(".py"):
        return 0
    subprocess.run(["uv", "run", "ruff", "format", file_path], capture_output=True, check=False)
    result = subprocess.run(
        ["uv", "run", "ruff", "check", "--fix", file_path],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        print(f"ruff findings in {file_path}:\n{result.stdout[-2000:]}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
