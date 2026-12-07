"""Report which checks of one workflow ran on a fork for a commit, against upstream.

A thin entry point for the fork test (DECISIONS.md D-073, ``docs/spikes/fork-test.md``).
The logic, and its rules for scope and duplicate job names, live in
``grader_audit.app.fork_checks`` (D-074). Every GitHub call is a read-only ``gh api -X GET``.

Example::

    uv run python scripts/fork_checks.py --fork YOU/packaging --upstream pypa/packaging \
        --workflow test.yml --sha <40-char sha> --json runs/spikes/fork-test/packaging-control.json
"""

from __future__ import annotations

from grader_audit.app.fork_checks import main

if __name__ == "__main__":
    raise SystemExit(main())
