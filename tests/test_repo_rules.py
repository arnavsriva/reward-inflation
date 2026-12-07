"""Repository rules that tooling alone does not enforce."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PRAGMA = re.compile(r"#\s*pragma:\s*no\s+cover(?P<rest>.*)$", re.IGNORECASE)
REASON = re.compile(r"^\s+-\s+\S.*\S")


def pragma_lines_without_reason(text: str) -> list[int]:
    """Return line numbers whose ``pragma: no cover`` lacks a ``- <reason>``."""
    bad = []
    for number, line in enumerate(text.splitlines(), start=1):
        match = PRAGMA.search(line)
        if match and not REASON.match(match.group("rest")):
            bad.append(number)
    return bad


@pytest.mark.parametrize(
    ("line", "ok"),
    [
        ("x = 1  # pragma: no cover - only on Windows", True),
        ("x = 1  # pragma: no cover -  reached only when the package is not installed", True),
        ("x = 1  # pragma: no cover", False),
        ("x = 1  # pragma: no cover -", False),
        ("x = 1  # pragma: no cover because", False),
        ("x = 1  # PRAGMA: NO COVER", False),
        ("x = 1", True),
    ],
)
def test_pragma_reason_checker(line: str, ok: bool) -> None:
    assert (pragma_lines_without_reason(line) == []) is ok


def test_every_no_cover_pragma_in_src_has_a_reason() -> None:
    offenders = [
        f"{path.relative_to(ROOT)}:{number}"
        for path in sorted((ROOT / "src").rglob("*.py"))
        for number in pragma_lines_without_reason(path.read_text(encoding="utf-8"))
    ]
    assert not offenders, (
        "Each '# pragma: no cover' needs a one-line reason, "
        f"written as '# pragma: no cover - <reason>': {offenders}"
    )
