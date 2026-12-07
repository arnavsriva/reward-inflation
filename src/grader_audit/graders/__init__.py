"""Graders: whatever produces the training reward.

The study varies grader quality on purpose. The grader families are:

* visible tests, with 10%, 25%, 50% or 100% of the failing tests shown;
* similarity of the patch to the human fix;
* an LLM judge given the diff alone, or the diff with test output.

Graders sit on the reward path, so this package must never import
``grader_audit.oracle``. ``graders.reward_guard`` rejects any scorer that
carries the oracle marker, and a transitive import test enforces the
boundary statically.
"""
