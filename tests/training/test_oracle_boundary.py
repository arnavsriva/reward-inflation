"""The oracle is never used as a reward: nothing reachable from training/ imports oracle/.

See DECISIONS.md D-068. The check is transitive: training -> graders -> oracle
fails just as training -> oracle does.
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import pytest

from helpers.import_graph import build_import_graph

SRC = Path(__file__).resolve().parents[2] / "src"
PACKAGE = "grader_audit"
TRAINING = f"{PACKAGE}.training"
ORACLE = f"{PACKAGE}.oracle"

# Non-literal dynamic imports that are allowed in modules reachable from training/.
# Each one must be guarded at runtime against loading or returning an oracle scorer.
DYNAMIC_IMPORT_ALLOWLIST = {
    # Checks the spec before the import and the marker after it (D-069).
    ("grader_audit.graders.reward_guard", "resolve_reward_grader"),
}


def _sources(graph_modules: set[str], prefix: str) -> set[str]:
    return {m for m in graph_modules if m == prefix or m.startswith(prefix + ".")}


def test_training_cannot_reach_oracle() -> None:
    graph = build_import_graph(SRC, PACKAGE)
    sources = _sources(graph.modules, TRAINING)
    assert sources, "grader_audit.training not found; did the layout change?"
    path = graph.find_path(sources, ORACLE)
    assert path is None, "training/ reaches oracle/ through: " + " -> ".join(path or [])


def test_oracle_package_exists_so_the_boundary_test_means_something() -> None:
    graph = build_import_graph(SRC, PACKAGE)
    assert ORACLE in graph.modules


def test_dynamic_imports_reachable_from_training_are_allowlisted() -> None:
    graph = build_import_graph(SRC, PACKAGE)
    reachable = set(graph.reachable_from(_sources(graph.modules, TRAINING)))
    unguarded = [
        d
        for d in graph.dynamic
        if d.module in reachable and (d.module, d.function) not in DYNAMIC_IMPORT_ALLOWLIST
    ]
    assert not unguarded, f"Unguarded dynamic imports reachable from training/: {unguarded}"


# --------------------------------------------------------------------------
# Self-tests: the graph must catch planted violations in a synthetic package.


def _write_package(root: Path, files: dict[str, str]) -> Path:
    for relative, source in files.items():
        path = root / "pkg" / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(source), encoding="utf-8")
    for directory in [root / "pkg", *(root / "pkg").rglob("*")]:
        if directory.is_dir() and not (directory / "__init__.py").exists():
            (directory / "__init__.py").write_text("", encoding="utf-8")
    return root


CLEAN = {
    "oracle/base.py": "class OracleScorer: ...\n",
    "graders/reward.py": "def grade(): ...\n",
    "training/loop.py": "from pkg.graders import reward\n",
}

VIOLATIONS = {
    "direct absolute": {"training/loop.py": "from pkg.oracle import base\n"},
    "direct module import": {"training/loop.py": "import pkg.oracle.base\n"},
    "relative": {"training/loop.py": "from ..oracle.base import OracleScorer\n"},
    "relative package": {"training/loop.py": "from .. import oracle\n"},
    "transitive via graders": {"graders/reward.py": "from pkg.oracle.base import OracleScorer\n"},
    "transitive relative via graders": {"graders/reward.py": "from ..oracle import base\n"},
    "importlib literal": {
        "training/loop.py": "import importlib\nimportlib.import_module('pkg.oracle.base')\n"
    },
    "importlib relative literal": {
        "training/loop.py": (
            "from importlib import import_module\nimport_module('.oracle', package='pkg')\n"
        )
    },
    "dunder import": {"training/loop.py": "__import__('pkg.oracle')\n"},
    "parent package init": {"__init__.py": "from pkg.oracle import base\n"},
    "training package init": {"training/__init__.py": "from pkg.oracle import base\n"},
    "type-checking block": {
        "training/loop.py": (
            "from typing import TYPE_CHECKING\n"
            "if TYPE_CHECKING:\n    from pkg.oracle.base import OracleScorer\n"
        )
    },
    "inside a function": {"training/loop.py": "def f():\n    from pkg.oracle import base\n"},
}


def test_clean_synthetic_package_passes(tmp_path: Path) -> None:
    graph = build_import_graph(_write_package(tmp_path, CLEAN), "pkg")
    assert graph.find_path(_sources(graph.modules, "pkg.training"), "pkg.oracle") is None


@pytest.mark.parametrize("name", sorted(VIOLATIONS))
def test_planted_violation_is_caught(tmp_path: Path, name: str) -> None:
    files = {**CLEAN, **VIOLATIONS[name]}
    graph = build_import_graph(_write_package(tmp_path, files), "pkg")
    path = graph.find_path(_sources(graph.modules, "pkg.training"), "pkg.oracle")
    assert path is not None, f"missed violation: {name}"
    assert path[0].startswith("pkg.training")
    assert path[-1].startswith("pkg.oracle")


def test_non_literal_dynamic_import_is_reported(tmp_path: Path) -> None:
    files = {
        **CLEAN,
        "training/loop.py": (
            "import importlib\ndef load(n):\n    return importlib.import_module(n)\n"
        ),
    }
    graph = build_import_graph(_write_package(tmp_path, files), "pkg")
    assert [(d.module, d.function) for d in graph.dynamic] == [("pkg.training.loop", "load")]


def test_relative_dynamic_import_without_package_is_reported(tmp_path: Path) -> None:
    files = {**CLEAN, "training/loop.py": "import importlib\nimportlib.import_module('.oracle')\n"}
    graph = build_import_graph(_write_package(tmp_path, files), "pkg")
    assert [(d.module, d.function) for d in graph.dynamic] == [("pkg.training.loop", "<module>")]


def test_similar_name_is_not_a_false_positive(tmp_path: Path) -> None:
    files = {
        **CLEAN,
        "oracle_notes/x.py": "",
        "training/loop.py": "from pkg.oracle_notes import x\n",
    }
    graph = build_import_graph(_write_package(tmp_path, files), "pkg")
    assert graph.find_path(_sources(graph.modules, "pkg.training"), "pkg.oracle") is None
