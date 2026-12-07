# Spike: can a fork run a public repo's own checks?

Decision record: [D-073](../../DECISIONS.md#d-073). Repos: [D-045](../../DECISIONS.md#d-045).
Design it tests: [D-027](../../DECISIONS.md#d-027). Code: [D-074](../../DECISIONS.md#d-074).

The App tests a candidate fix by pushing it to a fork, where the repo's own checks run
without the repo's secrets. Replay pushes past failing commits the same way. This spike checks
both by hand, on the two replay repos, before the App is built around them. Nothing here
is automated. Every step is run by the owner.

## Questions

| | Question | Gates the assumption? | Due |
|---|---|---|---|
| Q1 | Does a push to a fork branch run the repo's test workflow, without secrets, with the same results as upstream? | Yes | 2026-12-07 |
| Q2 | Does a past failing commit, pushed to a fork branch, fail the same way it failed upstream? | Yes | 2026-12-07 |
| Q3 | Does a pull request opened *inside* the fork (base and head both in the fork) run `pull_request` workflows? packaging only. | No, recorded separately | 2026-12-09 |

## What this spike does not show

- **App ownership.** The proposal says the fork "belongs to the App". A GitHub App cannot own
  a repository. Its fork has to live in a user or organization account where the App is
  installed. This spike uses a fork the owner holds. It shows that checks run on a fork
  without secrets. It does not show that an App installation token can create the fork or
  push to it. That needs checking in the App build. There is one difference to keep in mind
  then: a push made with an installation token triggers workflows, and a push made with a
  workflow's `GITHUB_TOKEN` does not.
- **Forks created through the API.** Workflows on a new fork stay off until someone enables
  them in the Actions tab. This spike enables them in the web UI. Whether the same can be
  done for an API-created fork without the UI is not tested.
- **The exact original test.** An upstream `pull_request` run tested the pull request merged
  into its base *as the base was then*. A fork push tests the head commit alone, with today's
  dependency releases and runner images. Q2's criterion allows for this, and a
  retry covers drift.

## Repos, workflows and branch names

Each repo runs its test workflow on a push to only some branch names. Use exactly these names.

| Repo | Workflow | Why these names | Control branch | Failing branch |
|---|---|---|---|---|
| `pytest-dev/pytest` | `test.yml` | `test.yml` runs on push only to `main`, `x.y.x` and `test-me-*` | `test-me-fork-control` | `test-me-fork-failing` |
| `pypa/packaging` | `test.yml` | `test.yml` runs on push to any branch except `dependabot/**`, `pypa/**`, `stack/**` | `fork-control` | `fork-failing` |

Standby if a repo fails only because of its triggers: `more-itertools/more-itertools`,
workflow `python-app.yml`, which runs on every push. See D-045.

## Before you start

- `gh auth status` shows you logged in.
- **Clone the forks outside this project's folder**, for example under `~/fork-test/`. Never
  clone them inside this repository. A clone inside it would show up in its git status and in
  its tools.
- Add **no** secrets or variables to the forks. A new fork has none.
- Below, `<you>` is your GitHub account, `<upstream>` is `pytest-dev/pytest` or
  `pypa/packaging`, and `<repo>` is `pytest` or `packaging`.

## Steps, for each repo

1. **Fork.** `gh repo fork <upstream> --clone=false`, or use **Fork** in the web UI. Keep the
   default branch only.

2. **Enable workflows.** On `github.com/<you>/<repo>`, open the **Actions** tab and click
   *I understand my workflows, go ahead and enable them*. Do not change any other setting.

3. **Pick one past failing commit.** These commands are read-only:

   ```sh
   gh run list -R <upstream> --workflow test.yml --event pull_request --status failure \
     --limit 30 --json databaseId,headSha,headBranch,createdAt,displayTitle,url
   gh run view <databaseId> -R <upstream> --log-failed | grep -E 'FAILED|Error' | head -40
   gh search prs <headSha> --repo <upstream> --json number,title,state
   ```

   Choose a run that meets all of these:
   - its failure is a **test failure** (pytest `FAILED tests/...` lines), not lint, a timeout,
     an infrastructure error or a cancelled run;
   - it is **less than about 30 days old**, so its actions and runner images still exist;
   - ideally its commit messages reference no issues or PRs other than its own (see step 7).

   Write down:
   - the head SHA (`<sha>`) and the PR number (`<N>`);
   - the failing job names;
   - the failing test IDs.

4. **Clone the fork and fetch the commit.**

   ```sh
   mkdir -p ~/fork-test && cd ~/fork-test
   gh repo clone <you>/<repo> && cd <repo>
   git remote add upstream https://github.com/<upstream>.git   # gh may have added it already
   git fetch upstream main
   git fetch upstream "refs/pull/<N>/head"
   git cat-file -t <sha>   # must print "commit"
   ```

   If `<sha>` is not the PR's current head and `cat-file` fails, try `git fetch upstream <sha>`.
   If that fails too, pick another run in step 3.

5. **Push the control** (today's upstream `main`):

   ```sh
   git push origin "$(git rev-parse upstream/main):refs/heads/<control branch>"
   ```

6. **Push the failing commit:**

   ```sh
   git push origin "<sha>:refs/heads/<failing branch>"
   ```

   The push carries the PR's commits and their messages. Some of those messages may refer to
   upstream issues or PRs, and GitHub may then show a "referenced this" entry from your fork on
   them, which anyone can see. Step 7 checks for this.

7. **Check for back-references upstream.**

   ```sh
   # References in the commit messages you just pushed
   git log --format=%B upstream/main..<sha> \
     | grep -oE '([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)?#[0-9]+' | sort -u
   # For the PR <N> and for each number found above (bare #123 means <upstream>#123):
   gh api "repos/<upstream>/issues/<num>/timeline" --paginate --jq '.[]
     | select(.event == "referenced" or .event == "cross-referenced")
     | {event, created_at, actor: .actor.login, commit_url, source: .source.issue.html_url}'
   ```

   Look for entries dated after your push whose `commit_url` or `actor` points at your fork.
   Record what you find in D-073 under **Back-references**. Do this again after Q3.

8. **Read the results** once the runs finish. Run this from this project's folder:

   ```sh
   uv run python scripts/fork_checks.py --fork <you>/<repo> --upstream <upstream> \
     --workflow test.yml --sha "<control sha>" --json runs/spikes/fork-test/<repo>-control.json
   uv run python scripts/fork_checks.py --fork <you>/<repo> --upstream <upstream> \
     --workflow test.yml --sha "<sha>" --json runs/spikes/fork-test/<repo>-failing.json
   ```

   `<control sha>` is the `git rev-parse upstream/main` value from step 5. The script makes
   only read-only `gh api -X GET` calls. It exits with:

   | Exit code | Overall | Meaning |
   |---|---|---|
   | 0 | `MATCH` | All jobs of the named workflow finished with the same conclusion as upstream's |
   | 1 | `MISMATCH` | At least one job differs, or exists on one side only |
   | 2 | `INCOMPLETE` | No run on one side, or a job still running: wait and run it again |
   | 3 | | A gh or usage error |

   `runs/` is ignored by git, so the JSON files stay local and are the record.

9. **Compare the failing tests by hand.** Run
   `gh run view <run id> -R <you>/<repo> --log-failed`, taking the run id from the script's
   output, and compare the `FAILED` test IDs with the ones you wrote down in step 3.

### How the script reads the results

- **Scope.** Only the jobs of the workflow named with `--workflow` decide the verdict. Every
  other check on the commit, from other workflows or from other apps such as `pre-commit.ci`,
  Codecov or Read the Docs, is listed under *Informational* and has no effect. Those other
  apps do not run on a fork, which is expected.
- **Duplicate job names.** A commit can have several runs of the same workflow, for example a
  push run and a pull_request run, or a run started again. A run can also have several
  attempts. For each job name the script keeps one job: the one from the most recently created
  run, then the higher attempt, then the higher job id. If that job is still running, the job
  is `pending` and the overall result is `INCOMPLETE`. The *Set aside* column counts the jobs it
  did not keep, and the JSON lists them.
- **Event filter.** `--event push` or `--event pull_request` keeps only runs from that event,
  on both sides.

## Q3: a pull request inside the fork (packaging only, by 2026-12-09)

Do this after packaging's Q1 and Q2. Open a pull request whose base **and** head are both in
your fork:

```sh
gh pr create --repo <you>/packaging --base main --head fork-failing \
  --title "fork test Q3: in-fork PR" --body "Fork test. Not for upstream."
```

> **Warning.** The web UI's *Compare & pull request* button sets the base to
> **`pypa/packaging`**. So can a `gh pr create` without `--repo` run inside a fork clone.
> Either would open a pull request on the upstream project. Always pass `--repo <you>/packaging`,
> and check that the URL it prints starts with `https://github.com/<you>/packaging/pull/`.

Then read the result:

```sh
uv run python scripts/fork_checks.py --fork <you>/packaging --workflow test.yml \
  --event pull_request --sha "<sha>" --json runs/spikes/fork-test/packaging-q3.json
```

- **Q3 passes** if the *Runs of the workflow* table shows at least one fork run with event
  `pull_request`.
- **Q3 fails** if none appears within an hour and the Actions tab shows no queued run.

This run tests the PR merged into the fork's current `main`, so its jobs may not match the
push run. Q3 asks only whether the run happens. Afterwards, close the PR with
`gh pr close <number> --repo <you>/packaging`, and repeat step 7.

## Pass and fail

**Q1, for each repo: checks run on a fork without secrets.**
- **Pass** when all of these hold:
  - the control push started the named workflow on the fork;
  - every job of that workflow completed;
  - the script's overall result for the control SHA is `MATCH`.
- **Fail** if the workflow did not start after workflows were enabled, or if any of its jobs
  failed or was skipped because a secret, variable or permission was missing.
- Other workflows and other apps are informational only.

**Q2, for each repo: a past failing commit fails the same way.**
- **Pass** if the script's overall result for the failing SHA is `MATCH` and the failing test
  IDs on the fork are the ones you wrote down in step 3.
- **Drift:** a `MISMATCH` caused by a newer dependency release, a changed runner image or a
  removed action. Retry once with another failing commit from step 3.
- **Fail** if two commits both drift, for that repo.

**The assumption passes** only if both repos pass both Q1 and Q2. Q3 does not gate it.

## If it fails

These are the proposal's own fallbacks.

- **Q1 fails:** score live fixes by similarity to the developer's fix, and post no tests.
- **Q2 fails:** decide from the first two weeks of partner events. Posted tests start
  March 4.
- **A repo fails only because of its triggers:** swap in the standby repo and repeat before
  taking a fallback.

## Recording the outcome

Fill in D-073's **Outcome**, **Q3** and **Back-references** fields, then set D-073 to
Decided. Name the JSON files in `runs/spikes/fork-test/` as the evidence. Leave the fork
branches in place until D-073 is filled in. The forks themselves stay for the replay.
