"""Runtime guard that keeps oracle scorers out of the reward path.

The oracle is never used as a reward. A static import test and this runtime
guard enforce that rule (DECISIONS.md D-068 and D-069).

* Every oracle scorer carries :data:`ORACLE_MARKER` as a class attribute set
  to ``True`` (see ``grader_audit.oracle.base.OracleScorer``).
* :func:`ensure_spec_not_oracle` rejects a grader spec that names the oracle
  package, before anything is imported.
* :func:`ensure_not_oracle` rejects any object that carries the marker,
  including through common wrappers, by attribute lookup only.
* :func:`resolve_reward_grader` combines both checks around the import.

This module never imports ``grader_audit.oracle``, and ``oracle.base`` spells
the marker out instead of importing it, so neither package loads the other.
"""

from __future__ import annotations

import functools
import importlib
from typing import Final

__all__ = [
    "ORACLE_MARKER",
    "ORACLE_PACKAGE",
    "OracleInRewardPathError",
    "ensure_not_oracle",
    "ensure_spec_not_oracle",
    "is_oracle_scorer",
    "resolve_reward_grader",
]

ORACLE_MARKER: Final = "__grader_audit_oracle__"
"""Name of the class attribute that marks an oracle scorer."""

ORACLE_PACKAGE: Final = "grader_audit.oracle"
"""Dotted name of the oracle package, which the reward path must never load."""


class OracleInRewardPathError(RuntimeError):
    """Raised when an oracle scorer, or a spec naming one, reaches the reward path."""


def _marked_in_class_dicts(cls: type) -> bool:
    """Return True if any class in ``cls``'s MRO sets the marker to True.

    Reading each class ``__dict__`` directly means a subclass cannot hide the
    marker by overriding it with a falsy value.
    """
    return any(vars(klass).get(ORACLE_MARKER) is True for klass in cls.__mro__)


def _wrapped_objects(obj: object) -> list[object]:
    """Return the objects that ``obj`` wraps, for the wrappers the guard knows."""
    inner: list[object] = []
    if isinstance(obj, functools.partial):
        inner.append(obj.func)
    for attribute in ("__wrapped__", "__func__", "__self__"):
        try:
            value = object.__getattribute__(obj, attribute)
        except AttributeError:
            continue
        inner.append(value)
    return inner


def is_oracle_scorer(obj: object) -> bool:
    """Return whether ``obj`` is, wraps, or is bound to an oracle scorer.

    The check looks at the object's own attributes, at every class in its type's
    MRO (or its own MRO when ``obj`` is a class), and recursively at objects
    reached through ``functools.partial.func``, ``__wrapped__``, ``__func__``
    and ``__self__``. There is no depth limit, so deep wrapping cannot hide the
    marker; a set of visited objects stops cycles.

    Args:
        obj: Any object that might be used as a reward grader.

    Returns:
        True if the object carries the oracle marker anywhere the guard looks.
    """
    seen: set[int] = set()
    stack: list[object] = [obj]
    while stack:
        current = stack.pop()
        if id(current) in seen:
            continue
        seen.add(id(current))
        if isinstance(current, type):
            if _marked_in_class_dicts(current):
                return True
        else:
            if _marked_in_class_dicts(type(current)):
                return True
            instance_dict = getattr(current, "__dict__", None)
            if isinstance(instance_dict, dict) and instance_dict.get(ORACLE_MARKER) is True:
                return True
        stack.extend(_wrapped_objects(current))
    return False


def ensure_not_oracle[T](obj: T, *, where: str = "reward path") -> T:
    """Return ``obj`` unchanged, or raise if it is an oracle scorer.

    Args:
        obj: The candidate reward grader.
        where: A short description of the caller, used in the error message.

    Returns:
        The same object, so the call can wrap an assignment.

    Raises:
        OracleInRewardPathError: If ``obj`` carries the oracle marker.
    """
    if is_oracle_scorer(obj):
        raise OracleInRewardPathError(
            f"{obj!r} is an oracle scorer and cannot be used on the {where}. "
            "The oracle is never used as a reward."
        )
    return obj


def _module_part(spec: str) -> str:
    """Return the module part of a ``module:attribute`` or dotted spec."""
    return spec.split(":", 1)[0].strip()


def ensure_spec_not_oracle(spec: str) -> None:
    """Reject a grader spec that names the oracle package, without importing it.

    Args:
        spec: A grader spec in ``package.module:attribute`` form.

    Raises:
        OracleInRewardPathError: If the module part is the oracle package or
            any module under it. The comparison ignores case, so a
            case-insensitive filesystem cannot be used to slip past it.
    """
    module = _module_part(spec).casefold()
    oracle = ORACLE_PACKAGE.casefold()
    if module == oracle or module.startswith(oracle + "."):
        raise OracleInRewardPathError(
            f"Grader spec {spec!r} names the oracle package {ORACLE_PACKAGE!r}. "
            "The oracle is never used as a reward."
        )


def resolve_reward_grader(spec: str) -> object:
    """Import and return the reward grader named by ``spec``, refusing the oracle.

    The spec is checked before the import, so an oracle module is never loaded
    by this call. The resolved object is then checked for the oracle marker, so
    an oracle scorer re-exported from another module is also refused.

    Args:
        spec: ``package.module:attribute``, where ``attribute`` may be dotted.

    Returns:
        The resolved grader object.

    Raises:
        ValueError: If the spec is not in ``module:attribute`` form.
        OracleInRewardPathError: If the spec or the resolved object is an
            oracle scorer.
    """
    module_name, separator, attribute_path = spec.partition(":")
    module_name, attribute_path = module_name.strip(), attribute_path.strip()
    if not separator or not module_name or not attribute_path:
        raise ValueError(f"Grader spec {spec!r} must look like 'package.module:attribute'.")
    ensure_spec_not_oracle(spec)
    # Dynamic import: allowed in the import-boundary test only because both
    # checks in this function surround it (tests/training/test_oracle_boundary.py).
    resolved: object = importlib.import_module(module_name)
    for part in attribute_path.split("."):
        resolved = getattr(resolved, part)
    return ensure_not_oracle(resolved, where=f"reward path (spec {spec!r})")
