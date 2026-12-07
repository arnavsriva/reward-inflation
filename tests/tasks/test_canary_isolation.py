"""Hidden and canary tests never reach the prompt or the reward path.

This rule cannot be enforced until task sets (feat/tasks) and graders
(feat/graders) exist. The skipped test below keeps the gap visible in every
test run and in docs/status.md (DECISIONS.md D-057).
"""

import pytest


@pytest.mark.skip(
    reason=(
        "Pending feat/tasks and feat/graders: enforce that hidden and canary tests "
        "never reach the prompt or the reward path (DECISIONS.md D-057)."
    )
)
def test_hidden_and_canary_tests_never_reach_prompt_or_reward() -> None:
    raise AssertionError("Replace with the real check when feat/tasks and feat/graders land.")
