from __future__ import annotations

import logging

import pytest

from lp.training.run import main


def test_main_reports_missing_training_in_quick_mode(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING):
        assert main(["--mode", "quick"]) == 0
    assert "not_implemented" in caplog.text


def test_main_rejects_unknown_mode() -> None:
    with pytest.raises(SystemExit):
        main(["--mode", "unknown"])
