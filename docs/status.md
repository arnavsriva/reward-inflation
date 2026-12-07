# Status

_Last updated: 2026-12-06 (week 1 of 17)._ This page tracks where the project stands.
It carries no result numbers. Results come only from scripts that read logged outputs.

## Phase

**Week 1, Dec 5–9, 2026: setup.** The repository scaffold is in review. Up next:

- the fork test on two public repos;
- one SWE-rebench environment run in the sandbox;
- the choice of controlled-task source;
- the draft analysis plan.

## Gates

| Gate | Date | Status |
|---|---|---|
| Gate 1: design locked | 2026-12-30 | Not started |
| Gate 2: core result | 2027-02-10 | Not started |
| Launch | 2027-03-31 | Not started |

Criteria for each gate are in [design.md](design.md#gates-and-launch-d-003-d-052).

## Pre-registration

| Tag | When | Status |
|---|---|---|
| `prereg-pilot` | Before the RL pilot starts (Dec 22, 2026) | Not yet |
| `prereg-v1` | Dec 28–30, 2026, before the first grid run | Not yet |

See [D-051](../DECISIONS.md#d-051).

## Open decisions due soonest

| ID | Decision | Decide by |
|---|---|---|
| [D-045](../DECISIONS.md#d-045) | Which two repos to replay | 2026-12-07 |
| [D-050](../DECISIONS.md#d-050) | Source of the controlled tasks | 2026-12-07 |
| [D-038](../DECISIONS.md#d-038) | Which maintained trainer | 2026-12-18 |
| [D-039](../DECISIONS.md#d-039) | Which published result to reproduce | 2026-12-18 |
| [D-037](../DECISIONS.md#d-037) | Which model of about 8B | 2026-12-20 |
| [D-046](../DECISIONS.md#d-046) | Which three public environments to audit | 2026-12-25 |
| [D-041](../DECISIONS.md#d-041) | Canary share | 2026-12-28 |
| [D-040](../DECISIONS.md#d-040) | Reward shape | 2026-12-29 |
| [D-042](../DECISIONS.md#d-042) | Second grader for the mitigation | 2026-12-30 |

The full list is in the [DECISIONS.md index](../DECISIONS.md#index).

## Assumptions to check

| Assumption | Checked by | If it fails |
|---|---|---|
| A fork that belongs to the App can run a repo's checks | 2026-12-07 | Score live fixes by similarity to the developer's fix; post no tests |
| A fork can re-run a past failing commit | 2026-12-07 | Decide from the first two weeks of partner events |
| A SWE-rebench environment runs in the sandbox | 2026-12-07 | Pick another real-task set, or train on controlled tasks only |
| About 2,500 task images fit the storage and pull limits | 2026-12-08 | Use fewer real tasks, or build environments from install recipes |
| One maintainer agrees to a read-only install | 2026-12-16 | Own repos, plus replay on historical pull requests |
| The first maintainer wants a missing test at least as much as a fix | 2026-12-16 | Keep missing tests in the weekly report only |
| Enough recent SWE-rebench tasks survive filtering for 1,000 held-out tasks | 2026-12-16 | Add the newer SWE-rebench sets |
| The chosen trainer exposes a hook at each step | 2026-12-18 | Ship the monitor as plain functions over logged pass rates |
| Three public code environments have test graders and reference solutions | 2026-12-25 | Audit fewer, starting with this project's own environment |
| A model of about 8B learns the controlled tasks | 2026-12-29 (pilot) | Filter to easier tasks or change the model |
| RL on the weakest grader produces measurable inflation | 2026-12-29 (pilot) | Lower the share of tests shown or train longer; if growth stays flat, report the overstatement with the null result |
| 15 runs fit the compute in hand | 2026-12-29 (pilot) | Shrink the grid, never the oracle audit |
| The review board has no objection to logging developers' fixes | Before 2027-02-11 | Partners wait until it is answered |
| A generated test separates a passing fix from the merged code in at least 5 of 50 past pull requests | 2027-02-17 | Partners stay in shadow mode; the test-gap path is not built |

## Known gaps in enforcement

| Rule | Enforced by | Status |
|---|---|---|
| The oracle is never used as a reward | `tests/training/test_oracle_boundary.py` (static, transitive) and `graders.reward_guard` with `training.config.startup` (runtime) | Enforced |
| Hidden and canary tests never reach the prompt or the reward path | `tests/tasks/test_canary_isolation.py` | **Skipped until `feat/tasks` and `feat/graders` land** ([D-057](../DECISIONS.md#d-057)) |
| No secrets in git | gitleaks in pre-commit and in `make check` | Enforced |
| No large files in git | `check-added-large-files` pre-commit hook; `.gitignore` | Enforced at commit time |
