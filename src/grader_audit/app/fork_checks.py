"""Report which checks of one workflow ran on a fork for a commit, against upstream.

This backs the fork test (DECISIONS.md D-073, ``docs/spikes/fork-test.md``). Given a
fork, a commit and one workflow file, it lists that workflow's jobs on the fork and,
when an upstream repo is named, compares each job's conclusion with upstream's for the
same commit. The App will reuse it to read check results on its fork (D-074).

**Read-only.** Every call goes through :func:`gh_get`, which runs ``gh api -X GET``
with no request fields, so it cannot write to GitHub.

**Scope.** Only the jobs of the workflow named with ``--workflow`` decide the verdict.
Every other check run on the commit, from other workflows or from other apps, is
listed as informational and has no effect on it.

**Duplicate job names.** A commit can have several runs of one workflow (several
events, or a run started again) and several attempts per run. For each job name the
job that wins is the one from the most recently created run, then the higher run
attempt, then the higher job id. If the winning job has not completed, the job is
``pending``. The jobs set aside are counted in the Markdown and listed in the JSON.

Exit codes of :func:`main`: 0 ``MATCH`` or ``UNCOMPARED`` (finished, no upstream
named), 1 ``MISMATCH``, 2 ``INCOMPLETE``, 3 a gh or usage error.
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import re
import subprocess
import sys
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Final

__all__ = [
    "EXIT_CODES",
    "CheckRun",
    "ForkChecksError",
    "GhApi",
    "Job",
    "Report",
    "ResolvedJob",
    "Row",
    "Side",
    "WorkflowRun",
    "build_report",
    "compare",
    "fetch_side",
    "gh_get",
    "main",
    "render_markdown",
    "resolve_duplicates",
]

GhApi = Callable[[str], Any]
"""Takes an API path with its query string and returns the parsed JSON body."""

PER_PAGE: Final = 100
EVENTS: Final = ("push", "pull_request")
EXIT_CODES: Final = {"MATCH": 0, "UNCOMPARED": 0, "MISMATCH": 1, "INCOMPLETE": 2}
USAGE_ERROR: Final = 3

_REPO = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
_SHA = re.compile(r"^[0-9a-f]{40}$")
_WORKFLOW = re.compile(r"^[A-Za-z0-9_.-]+\.ya?ml$")


class ForkChecksError(RuntimeError):
    """Raised for bad input or a failed ``gh`` call."""


@dataclass(frozen=True)
class WorkflowRun:
    """One run of the named workflow for the commit."""

    id: int
    event: str
    run_attempt: int
    created_at: str
    status: str
    conclusion: str | None
    check_suite_id: int
    url: str


@dataclass(frozen=True)
class Job:
    """One job attempt inside a kept workflow run."""

    name: str
    id: int
    run_id: int
    run_attempt: int
    run_created_at: str
    event: str
    status: str
    conclusion: str | None
    url: str


@dataclass(frozen=True)
class ResolvedJob:
    """The job that wins for one name, and the duplicates set aside."""

    job: Job
    set_aside: tuple[Job, ...]


@dataclass(frozen=True)
class CheckRun:
    """A check run on the commit that is not part of the named workflow."""

    name: str
    app: str
    status: str
    conclusion: str | None
    url: str


@dataclass(frozen=True)
class Side:
    """What one repo shows for the commit."""

    repo: str
    runs: tuple[WorkflowRun, ...]
    jobs: tuple[ResolvedJob, ...]
    informational: tuple[CheckRun, ...]


@dataclass(frozen=True)
class Row:
    """One job name compared across upstream and the fork."""

    name: str
    upstream: Job | None
    fork: Job | None
    verdict: str
    set_aside_upstream: int
    set_aside_fork: int


@dataclass(frozen=True)
class Report:
    """The full result for one commit."""

    sha: str
    workflow: str
    event: str | None
    fork: Side
    upstream: Side | None
    rows: tuple[Row, ...]
    overall: str
    notes: tuple[str, ...]


def gh_get(path: str) -> Any:
    """Run ``gh api -X GET <path>`` and return the parsed JSON.

    Args:
        path: API path with its query string, without a leading slash.

    Returns:
        The decoded JSON body.

    Raises:
        ForkChecksError: If gh is missing, exits non-zero or prints invalid JSON.
    """
    argv = ["gh", "api", "-X", "GET", path]
    try:
        done = subprocess.run(argv, capture_output=True, text=True, check=False)
    except FileNotFoundError as error:
        raise ForkChecksError("gh is not installed or not on PATH") from error
    if done.returncode != 0:
        raise ForkChecksError(f"gh api {path} failed: {done.stderr.strip()}")
    try:
        return json.loads(done.stdout)
    except json.JSONDecodeError as error:
        raise ForkChecksError(f"gh api {path} returned invalid JSON") from error


def _validate(repo: str, sha: str, workflow: str, event: str | None) -> None:
    """Reject input that is not a plain repo, full SHA, workflow file or known event."""
    if not _REPO.match(repo):
        raise ForkChecksError(f"repo must look like OWNER/NAME, got {repo!r}")
    if not _SHA.match(sha):
        raise ForkChecksError(f"sha must be a full 40-character lowercase hex SHA, got {sha!r}")
    if not _WORKFLOW.match(workflow):
        raise ForkChecksError(f"workflow must be a file name like test.yml, got {workflow!r}")
    if event is not None and event not in EVENTS:
        raise ForkChecksError(f"event must be one of {', '.join(EVENTS)}, got {event!r}")


def _paged(gh: GhApi, path: str, key: str, per_page: int) -> list[dict[str, Any]]:
    """Collect ``key`` items from every page of a list endpoint with ``total_count``."""
    items: list[dict[str, Any]] = []
    page = 1
    while True:
        body = gh(f"{path}&per_page={per_page}&page={page}")
        batch: list[dict[str, Any]] = body[key]
        items.extend(batch)
        if not batch or len(items) >= int(body["total_count"]):
            return items
        page += 1


def fetch_side(
    gh: GhApi,
    repo: str,
    sha: str,
    workflow: str,
    event: str | None = None,
    per_page: int = PER_PAGE,
) -> Side:
    """Read one repo's runs of ``workflow``, their jobs, and the other check runs.

    Args:
        gh: Read-only API caller.
        repo: ``OWNER/NAME``.
        sha: Full commit SHA.
        workflow: Workflow file name, such as ``test.yml``.
        event: Keep only runs from this event, if given.
        per_page: Page size for list endpoints.

    Returns:
        The repo's side of the report, with duplicates resolved.
    """
    suffix = f".github/workflows/{workflow}"
    raw_runs = _paged(gh, f"repos/{repo}/actions/runs?head_sha={sha}", "workflow_runs", per_page)
    runs = tuple(
        WorkflowRun(
            id=int(r["id"]),
            event=str(r["event"]),
            run_attempt=int(r["run_attempt"]),
            created_at=str(r["created_at"]),
            status=str(r["status"]),
            conclusion=r["conclusion"],
            check_suite_id=int(r["check_suite_id"]),
            url=str(r["html_url"]),
        )
        for r in raw_runs
        if str(r["path"]).endswith(suffix) and (event is None or r["event"] == event)
    )
    jobs: list[Job] = []
    for run in runs:
        raw_jobs = _paged(
            gh, f"repos/{repo}/actions/runs/{run.id}/jobs?filter=all", "jobs", per_page
        )
        jobs.extend(
            Job(
                name=str(j["name"]),
                id=int(j["id"]),
                run_id=run.id,
                run_attempt=int(j["run_attempt"]),
                run_created_at=run.created_at,
                event=run.event,
                status=str(j["status"]),
                conclusion=j["conclusion"],
                url=str(j["html_url"]),
            )
            for j in raw_jobs
        )
    kept_suites = {run.check_suite_id for run in runs}
    raw_checks = _paged(
        gh, f"repos/{repo}/commits/{sha}/check-runs?filter=all", "check_runs", per_page
    )
    informational = tuple(
        CheckRun(
            name=str(c["name"]),
            app=str((c.get("app") or {}).get("slug", "unknown")),
            status=str(c["status"]),
            conclusion=c["conclusion"],
            url=str(c["html_url"]),
        )
        for c in raw_checks
        if int((c.get("check_suite") or {}).get("id", -1)) not in kept_suites
    )
    return Side(repo=repo, runs=runs, jobs=resolve_duplicates(jobs), informational=informational)


def resolve_duplicates(jobs: Sequence[Job]) -> tuple[ResolvedJob, ...]:
    """Pick one job per name: latest run, then higher attempt, then higher job id.

    Args:
        jobs: Every job attempt from the kept runs.

    Returns:
        One :class:`ResolvedJob` per name, sorted by name.
    """
    by_name: dict[str, list[Job]] = {}
    for job in jobs:
        by_name.setdefault(job.name, []).append(job)
    resolved = []
    for name in sorted(by_name):
        ordered = sorted(
            by_name[name], key=lambda j: (j.run_created_at, j.run_attempt, j.id), reverse=True
        )
        resolved.append(ResolvedJob(job=ordered[0], set_aside=tuple(ordered[1:])))
    return tuple(resolved)


def _row_verdict(upstream: Job | None, fork: Job | None, compared: bool) -> str:
    """Return the verdict for one job name."""
    if any(j is not None and j.status != "completed" for j in (upstream, fork)):
        return "pending"
    if not compared:
        return "uncompared"
    if fork is None:
        return "missing-on-fork"
    if upstream is None:
        return "fork-only"
    return "match" if upstream.conclusion == fork.conclusion else "differs"


def compare(fork: Side, upstream: Side | None) -> tuple[tuple[Row, ...], str, tuple[str, ...]]:
    """Compare the named workflow's jobs on the fork with upstream's.

    Args:
        fork: The fork's side.
        upstream: Upstream's side, or None to list the fork alone.

    Returns:
        The rows, the overall verdict and any notes that explain it.
    """
    fork_jobs = {r.job.name: r for r in fork.jobs}
    up_jobs = {r.job.name: r for r in upstream.jobs} if upstream else {}
    rows = []
    for name in sorted(fork_jobs.keys() | up_jobs.keys()):
        f, u = fork_jobs.get(name), up_jobs.get(name)
        rows.append(
            Row(
                name=name,
                upstream=u.job if u else None,
                fork=f.job if f else None,
                verdict=_row_verdict(
                    u.job if u else None, f.job if f else None, upstream is not None
                ),
                set_aside_upstream=len(u.set_aside) if u else 0,
                set_aside_fork=len(f.set_aside) if f else 0,
            )
        )
    notes = []
    if not fork.runs:
        notes.append(f"no run of the workflow on {fork.repo} for this commit")
    if upstream is not None and not upstream.runs:
        notes.append(f"no run of the workflow on {upstream.repo} for this commit")
    if any(row.verdict == "pending" for row in rows):
        notes.append("some jobs have not completed")
    if notes:
        overall = "INCOMPLETE"
    elif upstream is None:
        overall = "UNCOMPARED"
    elif all(row.verdict == "match" for row in rows):
        overall = "MATCH"
    else:
        overall = "MISMATCH"
    return tuple(rows), overall, tuple(notes)


def build_report(
    gh: GhApi,
    fork: str,
    sha: str,
    workflow: str,
    upstream: str | None = None,
    event: str | None = None,
) -> Report:
    """Validate input, read both sides and compare them.

    Args:
        gh: Read-only API caller.
        fork: Fork repo, ``OWNER/NAME``.
        sha: Full commit SHA.
        workflow: Workflow file name.
        upstream: Upstream repo, if a comparison is wanted.
        event: Keep only runs from this event, on both sides.

    Returns:
        The report.

    Raises:
        ForkChecksError: If any input is malformed.
    """
    _validate(fork, sha, workflow, event)
    if upstream is not None:
        _validate(upstream, sha, workflow, event)
    fork_side = fetch_side(gh, fork, sha, workflow, event)
    up_side = fetch_side(gh, upstream, sha, workflow, event) if upstream else None
    rows, overall, notes = compare(fork_side, up_side)
    return Report(sha, workflow, event, fork_side, up_side, rows, overall, notes)


def _result(job: Job | None) -> str:
    """Format a job's outcome for a table cell."""
    if job is None:
        return "—"
    return job.conclusion if job.status == "completed" and job.conclusion else job.status


def render_markdown(report: Report) -> str:
    """Render the report as Markdown.

    Args:
        report: The report to render.

    Returns:
        Markdown text ending in a newline.
    """
    sides = [("fork", report.fork)] + ([("upstream", report.upstream)] if report.upstream else [])
    lines = [
        f"# Fork checks: {report.workflow} at {report.sha}",
        "",
        f"- Fork: `{report.fork.repo}`",
        f"- Upstream: `{report.upstream.repo}`" if report.upstream else "- Upstream: not named",
        f"- Event filter: {report.event or 'none'}",
        f"- **Overall: {report.overall}**",
        *(f"- Note: {note}" for note in report.notes),
        "",
        "## Runs of the workflow",
        "",
        "| Side | Run | Event | Attempt | Status | Conclusion |",
        "|---|---|---|---|---|---|",
    ]
    for label, side in sides:
        lines.extend(
            f"| {label} | [{run.id}]({run.url}) | {run.event} | {run.run_attempt} "
            f"| {run.status} | {run.conclusion or '—'} |"
            for run in side.runs
        )
    lines += [
        "",
        "## Jobs",
        "",
        "| Job | Upstream | Fork | Verdict | Set aside (upstream / fork) |",
        "|---|---|---|---|---|",
    ]
    lines.extend(
        f"| {row.name} | {_result(row.upstream)} | {_result(row.fork)} | {row.verdict} "
        f"| {row.set_aside_upstream} / {row.set_aside_fork} |"
        for row in report.rows
    )
    lines += ["", "## Informational (no effect on the verdict)", ""]
    for label, side in sides:
        if not side.informational:
            lines.append(f"- {label}: none")
        lines.extend(
            f"- {label}: {check.name} ({check.app}): {check.conclusion or check.status}"
            for check in side.informational
        )
    return "\n".join(lines) + "\n"


class _Parser(argparse.ArgumentParser):
    """Argument parser that raises instead of exiting, so usage errors exit with 3."""

    def error(self, message: str) -> Any:
        """Raise :class:`ForkChecksError` with argparse's message."""
        raise ForkChecksError(message)


def _parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = _Parser(description=__doc__.splitlines()[0] if __doc__ else None)
    parser.add_argument("--fork", required=True, help="fork repo, OWNER/NAME")
    parser.add_argument("--sha", required=True, help="full 40-character commit SHA")
    parser.add_argument("--workflow", required=True, help="workflow file name, e.g. test.yml")
    parser.add_argument("--upstream", help="upstream repo to compare with, OWNER/NAME")
    parser.add_argument("--event", choices=EVENTS, help="keep only runs from this event")
    parser.add_argument("--json", type=Path, help="also write the report as JSON to this path")
    return parser


def main(argv: Sequence[str] | None = None, gh: GhApi = gh_get) -> int:
    """Run the command line.

    Args:
        argv: Arguments without the program name; defaults to ``sys.argv[1:]``.
        gh: Read-only API caller, replaced in tests.

    Returns:
        The exit code: see :data:`EXIT_CODES`, or 3 on a gh or usage error.
    """
    try:
        args = _parser().parse_args(argv)
        report = build_report(gh, args.fork, args.sha, args.workflow, args.upstream, args.event)
    except ForkChecksError as error:
        print(f"fork_checks: {error}", file=sys.stderr)
        return USAGE_ERROR
    sys.stdout.write(render_markdown(report))
    if args.json is not None:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(dataclasses.asdict(report), indent=2) + "\n")
    return EXIT_CODES[report.overall]
