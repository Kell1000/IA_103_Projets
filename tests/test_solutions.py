"""Run the self-checks of every reference solution.

    python -m pytest tests/ -q

Each solution file defines a `check()` function with assertions. This test
imports every file in */Solutions/ and calls it.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SOLUTIONS = sorted(p for p in ROOT.glob("**/Solutions/*.py") if ".git" not in p.parts)


def test_solutions_found():
    assert len(SOLUTIONS) >= 35




@pytest.mark.parametrize("path", SOLUTIONS, ids=lambda p: p.stem)
def test_solution(path: Path, monkeypatch):
    # solutions may import their neighbours (e.g. special_functions)
    monkeypatch.syspath_prepend(str(path.parent))
    name = f"sol_{path.stem}"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    monkeypatch.setitem(sys.modules, name, module)  # needed by dataclasses
    spec.loader.exec_module(module)
    assert hasattr(module, "check"), f"{path.name} has no check() function"
    module.check()
