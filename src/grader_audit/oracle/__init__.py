"""The oracle: the best available measure of real quality.

The oracle is the hidden test suite, strengthened with generated tests that
pass on the human fix, and audited by hand on a sample of passing patches to
estimate its own false-pass rate. That error is carried into every interval.

The oracle is never used as a reward. Every oracle scorer subclasses
``oracle.base.OracleScorer``, which carries the marker that
``graders.reward_guard`` rejects, and nothing reachable from
``grader_audit.training`` may import this package.
"""
