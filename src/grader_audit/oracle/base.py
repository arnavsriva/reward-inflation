"""Base class that marks every oracle scorer.

Any class that measures real quality for the study subclasses
:class:`OracleScorer`. The class carries the marker named by
``grader_audit.graders.reward_guard.ORACLE_MARKER``, so the reward path can
refuse it by attribute lookup alone, without importing this package. This
module imports nothing from the package, so loading it pulls in no grader.
"""

from __future__ import annotations

from typing import ClassVar

__all__ = ["OracleScorer"]


class OracleScorer:
    """Base class for oracle scorers. Never used as a reward.

    The scoring interface is defined when the first oracle scorer is built
    (hidden tests strengthened with generated tests). Until then the class
    exists so that every oracle scorer inherits the marker.
    """

    # Must equal grader_audit.graders.reward_guard.ORACLE_MARKER; tests/oracle/test_base.py
    # checks that, so this module does not need to import the reward path.
    __grader_audit_oracle__: ClassVar[bool] = True
