from __future__ import annotations

import functools
import itertools
import sys
import textwrap
from collections.abc import Callable
from pathlib import Path

import pytest

from grader_audit.graders.reward_guard import (
    ORACLE_MARKER,
    ORACLE_PACKAGE,
    OracleInRewardPathError,
    ensure_not_oracle,
    ensure_spec_not_oracle,
    is_oracle_scorer,
    resolve_reward_grader,
)


class Marked:
    __grader_audit_oracle__ = True

    def score(self, patch: str) -> float:
        return 1.0


class MarkedSubclassThatTriesToUnmark(Marked):
    __grader_audit_oracle__ = False


class Clean:
    def score(self, patch: str) -> float:
        return 0.0


class FalsyMarker:
    __grader_audit_oracle__ = "yes"  # only the value True marks an oracle scorer


def clean_function(patch: str) -> float:
    return 0.0


def test_marker_constants() -> None:
    assert ORACLE_MARKER == "__grader_audit_oracle__"
    assert ORACLE_PACKAGE == "grader_audit.oracle"


@pytest.mark.parametrize(
    "candidate",
    [
        pytest.param(Marked, id="class"),
        pytest.param(Marked(), id="instance"),
        pytest.param(MarkedSubclassThatTriesToUnmark, id="subclass-unmark-class"),
        pytest.param(MarkedSubclassThatTriesToUnmark(), id="subclass-unmark-instance"),
        pytest.param(Marked().score, id="bound-method"),
        pytest.param(functools.partial(Marked().score), id="partial-of-bound-method"),
        pytest.param(functools.partial(Marked), id="partial-of-class"),
    ],
)
def test_oracle_scorers_are_detected(candidate: object) -> None:
    assert is_oracle_scorer(candidate)


def test_instance_marker_is_detected() -> None:
    obj = Clean()
    setattr(obj, ORACLE_MARKER, True)
    assert is_oracle_scorer(obj)


def test_functools_wraps_is_unwrapped() -> None:
    inner = Marked().score

    @functools.wraps(inner)
    def wrapper(patch: str) -> float:
        return inner(patch)

    assert is_oracle_scorer(wrapper)


def test_deep_wrapping_cannot_hide_the_marker() -> None:
    wrapped: Callable[..., object] = Marked().score
    for _ in range(500):
        wrapped = functools.partial(wrapped)
    assert is_oracle_scorer(wrapped)


@pytest.mark.parametrize(
    "candidate",
    [
        pytest.param(Clean, id="class"),
        pytest.param(Clean(), id="instance"),
        pytest.param(Clean().score, id="bound-method"),
        pytest.param(clean_function, id="function"),
        pytest.param(functools.partial(clean_function), id="partial"),
        pytest.param(FalsyMarker(), id="non-true-marker"),
        pytest.param(len, id="builtin"),
        pytest.param(42, id="int"),
        pytest.param(sys, id="module"),
    ],
)
def test_clean_objects_pass(candidate: object) -> None:
    assert not is_oracle_scorer(candidate)


def test_wrapper_cycle_terminates() -> None:
    def looped(patch: str) -> float:
        return 0.0

    looped.__wrapped__ = looped  # type: ignore[attr-defined]
    assert not is_oracle_scorer(looped)


def test_ensure_not_oracle_returns_clean_object() -> None:
    obj = Clean()
    assert ensure_not_oracle(obj) is obj


def test_ensure_not_oracle_raises_with_context() -> None:
    with pytest.raises(OracleInRewardPathError, match="never used as a reward") as info:
        ensure_not_oracle(Marked(), where="unit test")
    assert "unit test" in str(info.value)


@pytest.mark.parametrize(
    "spec",
    [
        "grader_audit.oracle",
        "grader_audit.oracle:OracleScorer",
        "grader_audit.oracle.base:OracleScorer",
        "  grader_audit.oracle.base:OracleScorer",
        "Grader_Audit.Oracle.Base:OracleScorer",
        "grader_audit.oracle.deep.module:thing.attr",
    ],
)
def test_oracle_specs_are_refused(spec: str) -> None:
    with pytest.raises(OracleInRewardPathError):
        ensure_spec_not_oracle(spec)


@pytest.mark.parametrize(
    "spec",
    [
        "grader_audit.graders.visible_tests:VisibleTestGrader",
        "grader_audit.oracle_notes:thing",  # shares a prefix, but is a different package
        "some_other_package.oracle:Grader",
    ],
)
def test_non_oracle_specs_pass(spec: str) -> None:
    ensure_spec_not_oracle(spec)


_counter = itertools.count()


def _write_module(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, source: str) -> str:
    name = f"_guard_fixture_{next(_counter)}"
    (tmp_path / f"{name}.py").write_text(textwrap.dedent(source), encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp_path))
    return name


def test_resolve_returns_clean_grader(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    module = _write_module(
        tmp_path,
        monkeypatch,
        """
        class Grader:
            class Inner:
                pass
        """,
    )
    resolved = resolve_reward_grader(f"{module}:Grader.Inner")
    assert isinstance(resolved, type)
    assert resolved.__name__ == "Inner"


def test_resolve_refuses_reexported_oracle_scorer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    module = _write_module(
        tmp_path, monkeypatch, "from grader_audit.oracle.base import OracleScorer as Sneaky\n"
    )
    with pytest.raises(OracleInRewardPathError, match=r"Sneaky|OracleScorer"):
        resolve_reward_grader(f"{module}:Sneaky")


def test_resolve_refuses_oracle_spec() -> None:
    with pytest.raises(OracleInRewardPathError):
        resolve_reward_grader("grader_audit.oracle.base:OracleScorer")


@pytest.mark.parametrize("spec", ["no_colon", ":attribute", "module:", "  :  ", ""])
def test_resolve_rejects_malformed_specs(spec: str) -> None:
    with pytest.raises(ValueError, match=r"package\.module:attribute"):
        resolve_reward_grader(spec)
