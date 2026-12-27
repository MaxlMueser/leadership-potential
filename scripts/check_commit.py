"""Abort when files that must never be committed are staged.

Checks real data, secrets and model artifacts, as a second barrier behind
.gitignore (which `git add -f` bypasses). Standard library only.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import PurePosixPath


def forbidden_reason(path: str) -> str | None:
    """Return why a repo-relative path must not be committed.

    Args:
        path: Path relative to the repository root, with forward slashes.

    Returns:
        A short German reason, or None if the path may be committed.
    """
    parts = PurePosixPath(path.lower()).parts
    name = parts[-1]
    if parts[:2] == ("data", "raw"):
        return "Rohdaten"
    if name == ".env" or (name.startswith(".env.") and name != ".env.example"):
        return "Secrets"
    if name.endswith(".joblib"):
        return "Modelldatei"
    if any(p == "model_bundle" or p.startswith("model_bundle_") for p in parts[:-1]):
        return "Model Bundle"
    return None


def staged_files() -> list[str]:
    """Return all staged paths except deletions, relative to the repository root."""
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--no-renames", "--diff-filter=d", "-z"],
        capture_output=True,
        check=True,
    )
    return [p for p in result.stdout.decode("utf-8").split("\0") if p]


def main() -> int:
    """Print every forbidden staged file and return 1 if there is one."""
    files = staged_files()
    found = [(path, reason) for path in files if (reason := forbidden_reason(path))]
    for path, reason in found:
        print(f"VERBOTEN ({reason}): {path}", file=sys.stderr)
    if found:
        print("Aus dem Staging nehmen: git restore --staged <datei>", file=sys.stderr)
        return 1
    print(f"check-commit: ok ({len(files)} gestagte Dateien)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
