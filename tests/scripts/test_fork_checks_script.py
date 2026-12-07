from __future__ import annotations

import runpy
import sys
from pathlib import Path

import pytest

import grader_audit.app.fork_checks as fork_checks

SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "fork_checks.py"


@pytest.mark.parametrize("code", [0, 1, 2, 3])
def test_script_delegates_to_main_and_passes_exit_code(
    monkeypatch: pytest.MonkeyPatch, code: int
) -> None:
    monkeypatch.setattr(fork_checks, "main", lambda: code)
    monkeypatch.setattr(sys, "argv", [str(SCRIPT)])
    with pytest.raises(SystemExit) as raised:
        runpy.run_path(str(SCRIPT), run_name="__main__")
    assert raised.value.code == code


def test_script_does_nothing_on_import() -> None:
    namespace = runpy.run_path(str(SCRIPT), run_name="not_main")
    assert namespace["main"] is fork_checks.main
