"""A config that names the oracle as the reward grader fails at startup (D-069)."""

from __future__ import annotations

import itertools
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

from grader_audit.graders.reward_guard import OracleInRewardPathError
from grader_audit.training.config import (
    ConfigError,
    RewardConfig,
    TrainingConfig,
    load_training_config,
    startup,
)

_counter = itertools.count()


def _config(tmp_path: Path, body: str) -> Path:
    path = tmp_path / f"config_{next(_counter)}.toml"
    path.write_text(textwrap.dedent(body), encoding="utf-8")
    return path


def _module(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, source: str) -> str:
    name = f"_config_fixture_{next(_counter)}"
    (tmp_path / f"{name}.py").write_text(textwrap.dedent(source), encoding="utf-8")
    monkeypatch.syspath_prepend(str(tmp_path))
    return name


def test_valid_config_starts(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    module = _module(tmp_path, monkeypatch, "class Grader:\n    pass\n")
    path = _config(tmp_path, f'[reward]\ngrader = " {module}:Grader "\n')
    config = load_training_config(path)
    assert config == TrainingConfig(reward=RewardConfig(grader=f"{module}:Grader"))
    started = startup(path)
    assert started.config == config
    assert getattr(started.reward_grader, "__name__", None) == "Grader"


@pytest.mark.parametrize(
    "grader",
    [
        "grader_audit.oracle.base:OracleScorer",
        "grader_audit.oracle:OracleScorer",
        "GRADER_AUDIT.ORACLE.base:OracleScorer",
    ],
)
def test_oracle_as_reward_fails_at_load(tmp_path: Path, grader: str) -> None:
    path = _config(tmp_path, f'[reward]\ngrader = "{grader}"\n')
    with pytest.raises(OracleInRewardPathError):
        load_training_config(path)
    with pytest.raises(OracleInRewardPathError):
        startup(path)


def test_oracle_as_reward_fails_without_importing_the_oracle(tmp_path: Path) -> None:
    path = _config(tmp_path, '[reward]\ngrader = "grader_audit.oracle.base:OracleScorer"\n')
    code = textwrap.dedent(
        f"""
        import sys
        from pathlib import Path
        from grader_audit.graders.reward_guard import OracleInRewardPathError
        from grader_audit.training.config import startup
        try:
            startup(Path({str(path)!r}))
        except OracleInRewardPathError:
            print("refused")
        print(sorted(m for m in sys.modules if m.startswith("grader_audit.oracle")))
        """
    )
    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert result.stdout.split() == ["refused", "[]"]


def test_reexported_oracle_scorer_fails_at_startup(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    module = _module(
        tmp_path, monkeypatch, "from grader_audit.oracle.base import OracleScorer as Grader\n"
    )
    path = _config(tmp_path, f'[reward]\ngrader = "{module}:Grader"\n')
    load_training_config(path)  # the name alone does not reveal the oracle
    with pytest.raises(OracleInRewardPathError):
        startup(path)


@pytest.mark.parametrize(
    ("body", "message"),
    [
        ("", "missing \\[reward\\] table"),
        ("reward = 3\n", "missing \\[reward\\] table"),
        ("[reward]\n", "grader must be a non-empty string"),
        ('[reward]\ngrader = ""\n', "grader must be a non-empty string"),
        ("[reward]\ngrader = 7\n", "grader must be a non-empty string"),
        ("[reward\n", "not valid TOML"),
    ],
)
def test_invalid_configs_are_rejected(tmp_path: Path, body: str, message: str) -> None:
    with pytest.raises(ConfigError, match=message):
        load_training_config(_config(tmp_path, body))
