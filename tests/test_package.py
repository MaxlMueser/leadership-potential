from __future__ import annotations

import importlib
import pkgutil

import lp


def test_version_is_set_after_installation() -> None:
    assert lp.__version__


def test_all_modules_are_importable() -> None:
    names = [m.name for m in pkgutil.walk_packages(lp.__path__, prefix="lp.")]
    assert "lp.models" in names
    for name in names:
        importlib.import_module(name)
