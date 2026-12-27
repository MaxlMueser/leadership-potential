"""Checks .gitignore, check_commit and the notebook scaffold in throwaway repositories."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "check_commit.py"


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    shutil.copy(ROOT / ".gitignore", tmp_path)
    return tmp_path


def stage(repo: Path, path: str) -> None:
    file = repo / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text("dummy", encoding="utf-8")
    subprocess.run(["git", "add", "-f", path], cwd=repo, check=True)


def run_check(repo: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT)], cwd=repo, capture_output=True, text=True, check=False
    )


@pytest.mark.parametrize(
    "path",
    [
        "data/raw/x.csv",
        "Data/Raw/x.csv",
        ".env",
        ".env.local",
        "sub/.env",
        "reports/run/pipeline.joblib",
        "model_bundle/metadata.json",
        "out/model_bundle_2027-01-15_xgboost/metadata.json",
    ],
)
def test_check_commit_fails_when_forbidden_file_is_staged(repo: Path, path: str) -> None:
    stage(repo, path)
    result = run_check(repo)
    assert result.returncode == 1
    assert path in result.stderr


@pytest.mark.parametrize(
    "path", [".env.example", "data/dummy/dummy.csv", "src/lp/bundle/export.py", "docs/raw/a.md"]
)
def test_check_commit_passes_when_allowed_file_is_staged(repo: Path, path: str) -> None:
    stage(repo, path)
    assert run_check(repo).returncode == 0


@pytest.mark.parametrize(
    ("path", "ignored"),
    [
        ("data/raw/x.csv", True),
        ("data/processed/x.parquet", True),
        ("data/interim/x.parquet", True),
        ("models/active/metadata.json", True),
        ("model_bundle/metadata.json", True),
        ("reports/run/pipeline.joblib", True),
        ("reports/run/study.db", True),
        ("reports/tmp/x.json", True),
        (".env", True),
        (".env.local", True),
        ("thesis/build/masterarbeit.docx", True),
        (".env.example", False),
        ("data/dummy/dummy.csv", False),
        ("src/lp/models/zoo.py", False),
        ("reports/run/metrics.json", False),
        ("thesis/tools/thesis.py", False),
        ("uv.lock", False),
    ],
)
def test_gitignore_separates_artifacts_from_sources(repo: Path, path: str, ignored: bool) -> None:
    result = subprocess.run(["git", "check-ignore", "-q", path], cwd=repo, check=False)
    assert result.returncode == (0 if ignored else 1)


def test_training_notebook_has_two_cells_without_outputs_or_token() -> None:
    text = (ROOT / "notebooks" / "01_training.ipynb").read_text(encoding="utf-8")
    cells = json.loads(text)["cells"]
    assert len(cells) == 2
    assert all(cell["outputs"] == [] for cell in cells)
    assert not re.search(r"github_pat_\w|ghp_\w", text)
