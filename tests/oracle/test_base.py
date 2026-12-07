from __future__ import annotations

import ast
from pathlib import Path

from grader_audit.graders.reward_guard import ORACLE_MARKER, is_oracle_scorer
from grader_audit.oracle import base
from grader_audit.oracle.base import OracleScorer


def test_marker_name_matches_the_guard() -> None:
    assert ORACLE_MARKER in vars(OracleScorer)
    assert vars(OracleScorer)[ORACLE_MARKER] is True


def test_oracle_scorer_and_subclasses_are_detected() -> None:
    class HiddenTests(OracleScorer):
        pass

    class TriesToUnmark(OracleScorer):
        __grader_audit_oracle__ = False

    for candidate in (OracleScorer, OracleScorer(), HiddenTests(), TriesToUnmark()):
        assert is_oracle_scorer(candidate)


def test_oracle_base_imports_nothing_from_the_package() -> None:
    tree = ast.parse(Path(base.__file__).read_text(encoding="utf-8"))
    imported = [
        node.module if isinstance(node, ast.ImportFrom) else alias.name
        for node in ast.walk(tree)
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    ]
    assert not [name for name in imported if name and name.startswith("grader_audit")]
