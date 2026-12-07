"""Training configuration and the startup checks that keep the oracle out of the reward.

A training config is a TOML file. The reward grader is named by a spec in
``package.module:attribute`` form::

    [reward]
    grader = "grader_audit.graders.visible_tests:VisibleTestGrader"

:func:`load_training_config` parses and validates the file and refuses any
grader spec that names ``grader_audit.oracle``, before anything is imported.
:func:`startup` also resolves the grader and refuses any object that carries
the oracle marker. Both raise
:class:`~grader_audit.graders.reward_guard.OracleInRewardPathError`.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path

from grader_audit.graders.reward_guard import ensure_spec_not_oracle, resolve_reward_grader

__all__ = [
    "ConfigError",
    "RewardConfig",
    "StartedTraining",
    "TrainingConfig",
    "load_training_config",
    "startup",
]


class ConfigError(ValueError):
    """Raised when a training config is missing a field or has the wrong type."""


@dataclass(frozen=True, slots=True)
class RewardConfig:
    """Reward settings.

    Attributes:
        grader: Spec of the reward grader, ``package.module:attribute``.
    """

    grader: str


@dataclass(frozen=True, slots=True)
class TrainingConfig:
    """A validated training config.

    Attributes:
        reward: The reward settings.
    """

    reward: RewardConfig


@dataclass(frozen=True, slots=True)
class StartedTraining:
    """The result of :func:`startup`: the config and its checked reward grader.

    Attributes:
        config: The validated config.
        reward_grader: The resolved grader, already checked for the oracle marker.
    """

    config: TrainingConfig
    reward_grader: object


def _parse(data: dict[str, object], source: str) -> TrainingConfig:
    """Build a :class:`TrainingConfig` from parsed TOML, checking every field."""
    reward = data.get("reward")
    if not isinstance(reward, dict):
        raise ConfigError(f"{source}: missing [reward] table.")
    grader = reward.get("grader")
    if not isinstance(grader, str) or not grader.strip():
        raise ConfigError(f"{source}: [reward] grader must be a non-empty string.")
    ensure_spec_not_oracle(grader)
    return TrainingConfig(reward=RewardConfig(grader=grader.strip()))


def load_training_config(path: Path) -> TrainingConfig:
    """Load and validate a training config without importing the reward grader.

    Args:
        path: Path to a TOML file.

    Returns:
        The validated config.

    Raises:
        ConfigError: If the file is not valid TOML or a field is missing.
        OracleInRewardPathError: If the reward grader spec names the oracle.
    """
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except tomllib.TOMLDecodeError as error:
        raise ConfigError(f"{path}: not valid TOML: {error}") from error
    return _parse(data, str(path))


def startup(path: Path) -> StartedTraining:
    """Run the startup checks for a training run.

    Loads the config, refuses an oracle spec before any import, then resolves
    the reward grader and refuses it if it carries the oracle marker.

    Args:
        path: Path to a TOML training config.

    Returns:
        The config and its checked reward grader.

    Raises:
        ConfigError: If the config is invalid.
        OracleInRewardPathError: If the oracle would reach the reward path.
    """
    config = load_training_config(path)
    grader = resolve_reward_grader(config.reward.grader)
    return StartedTraining(config=config, reward_grader=grader)
