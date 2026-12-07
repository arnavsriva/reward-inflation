from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any

import pytest

from grader_audit.app import fork_checks
from grader_audit.app.fork_checks import (
    EXIT_CODES,
    ForkChecksError,
    Job,
    build_report,
    compare,
    fetch_side,
    gh_get,
    main,
    render_markdown,
    resolve_duplicates,
)

SHA = "a" * 40
WF = "test.yml"
FORK = "me/proj"
UP = "org/proj"


def run(
    run_id: int,
    *,
    event: str = "push",
    path: str = ".github/workflows/test.yml",
    created: str = "2026-12-01T00:00:00Z",
    attempt: int = 1,
    suite: int | None = None,
    status: str = "completed",
    conclusion: str | None = "success",
) -> dict[str, Any]:
    return {
        "id": run_id,
        "event": event,
        "path": path,
        "run_attempt": attempt,
        "created_at": created,
        "status": status,
        "conclusion": conclusion,
        "check_suite_id": suite if suite is not None else run_id * 10,
        "html_url": f"https://example.test/runs/{run_id}",
    }


def job(
    job_id: int,
    name: str,
    conclusion: str | None = "success",
    *,
    attempt: int = 1,
    status: str = "completed",
) -> dict[str, Any]:
    return {
        "id": job_id,
        "name": name,
        "run_attempt": attempt,
        "status": status,
        "conclusion": conclusion,
        "html_url": f"https://example.test/jobs/{job_id}",
    }


def check(name: str, suite: int, app: str = "github-actions") -> dict[str, Any]:
    return {
        "name": name,
        "app": {"slug": app},
        "check_suite": {"id": suite},
        "status": "completed",
        "conclusion": "success",
        "html_url": f"https://example.test/checks/{name}",
    }


class FakeGh:
    """Serves one page per endpoint unless a list of pages is given."""

    def __init__(self) -> None:
        self.calls: list[str] = []
        self.pages: dict[str, list[dict[str, Any]]] = {}

    def repo(
        self,
        repo: str,
        runs: list[dict[str, Any]],
        jobs: dict[int, list[dict[str, Any]]],
        checks: list[dict[str, Any]] | None = None,
    ) -> FakeGh:
        self.pages[f"repos/{repo}/actions/runs?head_sha={SHA}"] = [
            {"total_count": len(runs), "workflow_runs": runs}
        ]
        for run_id, run_jobs in jobs.items():
            self.pages[f"repos/{repo}/actions/runs/{run_id}/jobs?filter=all"] = [
                {"total_count": len(run_jobs), "jobs": run_jobs}
            ]
        self.pages[f"repos/{repo}/commits/{SHA}/check-runs?filter=all"] = [
            {"total_count": len(checks or []), "check_runs": checks or []}
        ]
        return self

    def __call__(self, path: str) -> Any:
        self.calls.append(path)
        base, _, rest = path.partition("&per_page=")
        page = int(rest.split("&page=")[1])
        return self.pages[base][page - 1]


def simple(conclusion_fork: str = "success", conclusion_up: str = "success") -> FakeGh:
    gh = FakeGh()
    gh.repo(FORK, [run(1)], {1: [job(11, "py312", conclusion_fork)]})
    gh.repo(UP, [run(2, event="pull_request")], {2: [job(21, "py312", conclusion_up)]})
    return gh


def make_job(job_id: int, created: str, attempt: int, status: str = "completed") -> Job:
    return Job("py312", job_id, job_id, attempt, created, "push", status, "success", "u")


# --------------------------------------------------------------- scope


def test_only_the_named_workflow_decides_the_verdict() -> None:
    gh = FakeGh()
    gh.repo(
        FORK,
        [run(1), run(3, path=".github/workflows/lint.yml", conclusion="failure")],
        {1: [job(11, "py312")]},
        checks=[
            check("py312", 10),
            check("lint", 30),
            check("pre-commit.ci", 99, app="pre-commit-ci"),
        ],
    )
    gh.repo(UP, [run(2)], {2: [job(21, "py312")]}, checks=[check("codecov", 77, app="codecov")])

    report = build_report(gh, FORK, SHA, WF, UP)

    assert report.overall == "MATCH"
    assert [r.id for r in report.fork.runs] == [1]
    assert {c.name for c in report.fork.informational} == {"lint", "pre-commit.ci"}
    assert {c.app for c in report.upstream.informational} == {"codecov"}  # type: ignore[union-attr]
    assert not any("/runs/3/jobs" in call for call in gh.calls)


def test_event_filter_applies_to_both_sides() -> None:
    gh = FakeGh()
    gh.repo(FORK, [run(1), run(4, event="pull_request")], {4: [job(41, "py312", "failure")]})
    gh.repo(UP, [run(2, event="pull_request")], {2: [job(21, "py312", "failure")]})

    report = build_report(gh, FORK, SHA, WF, UP, event="pull_request")

    assert [r.event for r in report.fork.runs] == ["pull_request"]
    assert report.overall == "MATCH"
    assert "pull_request" in render_markdown(report)


def test_check_run_without_app_or_suite_is_informational() -> None:
    gh = FakeGh()
    bare = {"name": "odd", "status": "queued", "conclusion": None, "html_url": "u"}
    gh.repo(FORK, [run(1)], {1: [job(11, "py312")]}, checks=[bare])
    side = fetch_side(gh, FORK, SHA, WF)
    assert side.informational[0].app == "unknown"


# --------------------------------------------------------------- duplicates


def test_latest_run_wins_over_earlier_event() -> None:
    gh = FakeGh()
    gh.repo(
        FORK,
        [
            run(1, created="2026-12-01T00:00:00Z"),
            run(4, event="pull_request", created="2026-12-02T00:00:00Z"),
        ],
        {1: [job(11, "py312", "failure")], 4: [job(41, "py312", "success")]},
    )
    side = fetch_side(gh, FORK, SHA, WF)
    (resolved,) = side.jobs
    assert resolved.job.id == 41
    assert [j.id for j in resolved.set_aside] == [11]


def test_higher_attempt_wins_within_a_run() -> None:
    resolved = resolve_duplicates([make_job(5, "t", 1), make_job(6, "t", 2)])
    assert resolved[0].job.run_attempt == 2


def test_higher_job_id_breaks_a_full_tie() -> None:
    resolved = resolve_duplicates([make_job(9, "t", 1), make_job(8, "t", 1)])
    assert resolved[0].job.id == 9
    assert len(resolved[0].set_aside) == 1


def test_latest_attempt_still_running_is_pending() -> None:
    gh = FakeGh()
    gh.repo(
        FORK,
        [run(1, attempt=2, status="in_progress", conclusion=None)],
        {1: [job(11, "py312", "failure"), job(12, "py312", None, attempt=2, status="in_progress")]},
    )
    gh.repo(UP, [run(2)], {2: [job(21, "py312")]})
    report = build_report(gh, FORK, SHA, WF, UP)
    assert report.rows[0].verdict == "pending"
    assert report.rows[0].set_aside_fork == 1
    assert report.overall == "INCOMPLETE"
    assert "| in_progress |" in render_markdown(report)


# --------------------------------------------------------------- verdicts


def test_differs_is_mismatch() -> None:
    report = build_report(simple("success", "failure"), FORK, SHA, WF, UP)
    assert report.rows[0].verdict == "differs"
    assert report.overall == "MISMATCH"


def test_missing_on_fork_and_fork_only() -> None:
    gh = FakeGh()
    gh.repo(FORK, [run(1)], {1: [job(11, "a")]})
    gh.repo(UP, [run(2)], {2: [job(21, "b")]})
    report = build_report(gh, FORK, SHA, WF, UP)
    assert {r.name: r.verdict for r in report.rows} == {"a": "fork-only", "b": "missing-on-fork"}
    assert report.overall == "MISMATCH"


def test_no_runs_on_either_side_is_incomplete() -> None:
    gh = FakeGh()
    gh.repo(FORK, [], {})
    gh.repo(UP, [], {})
    report = build_report(gh, FORK, SHA, WF, UP)
    assert report.overall == "INCOMPLETE"
    assert len(report.notes) == 2


def test_without_upstream_is_uncompared() -> None:
    gh = FakeGh().repo(FORK, [run(1)], {1: [job(11, "py312")]})
    report = build_report(gh, FORK, SHA, WF)
    assert report.upstream is None
    assert report.rows[0].verdict == "uncompared"
    assert report.overall == "UNCOMPARED"
    assert "not named" in render_markdown(report)


def test_compare_directly_with_no_upstream_and_no_runs() -> None:
    gh = FakeGh().repo(FORK, [], {})
    rows, overall, notes = compare(fetch_side(gh, FORK, SHA, WF), None)
    assert rows == ()
    assert overall == "INCOMPLETE"
    assert notes


# --------------------------------------------------------------- pagination


def test_pagination_reads_until_total_count() -> None:
    gh = FakeGh()
    base = f"repos/{FORK}/actions/runs?head_sha={SHA}"
    gh.repo(FORK, [], {1: [job(11, "a")], 2: [job(21, "b")]})
    gh.pages[base] = [
        {"total_count": 2, "workflow_runs": [run(1)]},
        {"total_count": 2, "workflow_runs": [run(2)]},
    ]
    side = fetch_side(gh, FORK, SHA, WF, per_page=1)
    assert [r.id for r in side.runs] == [1, 2]
    assert f"{base}&per_page=1&page=2" in gh.calls


def test_pagination_stops_on_an_empty_page() -> None:
    gh = FakeGh()
    base = f"repos/{FORK}/actions/runs?head_sha={SHA}"
    gh.repo(FORK, [], {})
    gh.pages[base] = [{"total_count": 5, "workflow_runs": []}]
    assert fetch_side(gh, FORK, SHA, WF).runs == ()


# --------------------------------------------------------------- validation


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"fork": "no-slash"}, "OWNER/NAME"),
        ({"fork": "a/b; rm -rf"}, "OWNER/NAME"),
        ({"upstream": "x"}, "OWNER/NAME"),
        ({"sha": "abc1234"}, "40-character"),
        ({"sha": "A" * 40}, "40-character"),
        ({"workflow": "../x.yml"}, "file name"),
        ({"workflow": "test.txt"}, "file name"),
        ({"event": "schedule"}, "event"),
    ],
)
def test_bad_input_is_rejected_before_any_call(kwargs: dict[str, str], message: str) -> None:
    gh = FakeGh()
    args = {"fork": FORK, "sha": SHA, "workflow": WF, "upstream": UP, "event": None} | kwargs
    with pytest.raises(ForkChecksError, match=message):
        build_report(gh, **args)  # type: ignore[arg-type]
    assert gh.calls == []


# --------------------------------------------------------------- main


def test_main_prints_markdown_writes_json_and_returns_exit_code(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    out = tmp_path / "nested" / "r.json"
    code = main(
        ["--fork", FORK, "--upstream", UP, "--sha", SHA, "--workflow", WF, "--json", str(out)],
        gh=simple(),
    )
    assert code == EXIT_CODES["MATCH"] == 0
    assert "**Overall: MATCH**" in capsys.readouterr().out
    data = json.loads(out.read_text())
    assert data["overall"] == "MATCH"
    assert data["rows"][0]["fork"]["id"] == 11


@pytest.mark.parametrize(("fork_result", "code"), [("failure", 1), ("success", 0)])
def test_main_exit_codes(fork_result: str, code: int) -> None:
    argv = ["--fork", FORK, "--upstream", UP, "--sha", SHA, "--workflow", WF]
    assert main(argv, gh=simple(fork_result)) == code


def test_main_incomplete_is_2() -> None:
    gh = FakeGh().repo(FORK, [], {})
    assert main(["--fork", FORK, "--sha", SHA, "--workflow", WF], gh=gh) == 2


@pytest.mark.parametrize(
    "argv",
    [
        ["--fork", FORK, "--sha", SHA],
        ["--fork", "bad", "--sha", SHA, "--workflow", WF],
        ["--fork", FORK, "--sha", SHA, "--workflow", WF, "--event", "schedule"],
    ],
)
def test_main_usage_errors_exit_3(argv: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert main(argv, gh=FakeGh()) == 3
    assert "fork_checks:" in capsys.readouterr().err


def test_main_gh_error_exits_3(capsys: pytest.CaptureFixture[str]) -> None:
    def failing(path: str) -> Any:
        raise ForkChecksError("boom")

    assert main(["--fork", FORK, "--sha", SHA, "--workflow", WF], gh=failing) == 3
    assert "boom" in capsys.readouterr().err


def test_markdown_lists_runs_and_empty_informational() -> None:
    text = render_markdown(build_report(simple(), FORK, SHA, WF, UP))
    assert "| fork | [1](https://example.test/runs/1) | push | 1 | completed | success |" in text
    assert "- upstream: none" in text
    assert text.endswith("\n")


# --------------------------------------------------------------- gh_get is read-only


class Done:
    def __init__(self, returncode: int, stdout: str = "", stderr: str = "") -> None:
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


def test_gh_get_runs_only_a_get(monkeypatch: pytest.MonkeyPatch) -> None:
    seen: list[list[str]] = []

    def fake_run(argv: list[str], **kwargs: Any) -> Done:
        seen.append(argv)
        return Done(0, '{"ok": true}')

    monkeypatch.setattr(subprocess, "run", fake_run)
    assert gh_get("repos/o/r") == {"ok": True}
    (argv,) = seen
    assert argv[:4] == ["gh", "api", "-X", "GET"]
    assert not {"-f", "-F", "--field", "--raw-field", "--input"} & set(argv)


@pytest.mark.parametrize(
    ("behaviour", "message"),
    [("missing", "not installed"), ("nonzero", "HTTP 404"), ("badjson", "invalid JSON")],
)
def test_gh_get_errors(monkeypatch: pytest.MonkeyPatch, behaviour: str, message: str) -> None:
    def fake_run(argv: list[str], **kwargs: Any) -> Done:
        if behaviour == "missing":
            raise FileNotFoundError("gh")
        if behaviour == "nonzero":
            return Done(1, stderr="HTTP 404")
        return Done(0, "not json")

    monkeypatch.setattr(subprocess, "run", fake_run)
    with pytest.raises(ForkChecksError, match=message):
        gh_get("repos/o/r")


def test_module_only_calls_gh_through_gh_get() -> None:
    source = Path(fork_checks.__file__).read_text(encoding="utf-8")
    assert source.count("subprocess.run(") == 1
    assert '"-X", "GET"' in source
