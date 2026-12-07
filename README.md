# reward-inflation

[![CI](https://github.com/arnavsriva/reward-inflation/actions/workflows/ci.yml/badge.svg)](https://github.com/arnavsriva/reward-inflation/actions/workflows/ci.yml)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

When does a training reward stop tracking real quality? This project trains an
open-weight model of about 8B with RL on short code repairs. It varies the quality of
the grader that produces the reward on purpose, and measures **reward inflation**: the
gain the grader reports minus the gain a strengthened, audited oracle reports. It then
asks two production questions. Can inflation be predicted before training, from a
grader's errors on a probe set? Can it be caught during training without ground truth,
from held-out canary tests the model never sees? The results are checked on real pull
requests through a GitHub App. The App starts read-only in shadow mode and later posts
the tests a repo's checks were missing. The grader-audit library (`grader_audit`)
packages the probe check and canary monitor so other teams can run them inside their own
training.

## Status

**Pre-alpha. Week 1 of 17.** Only the repository scaffold exists: package layout,
tooling, CI, the decision log, and the guards that keep the oracle out of the reward
path. There are no results yet. See [docs/status.md](docs/status.md).

## Quickstart

Requires [uv](https://docs.astral.sh/uv/) and `make`. uv installs Python 3.12 if needed.

```sh
git clone https://github.com/arnavsriva/reward-inflation.git
cd reward-inflation
make install   # uv sync --locked --extra dev
make hooks     # install pre-commit hooks (ruff, mypy, gitleaks, large files)
make check     # lint, type-check, tests with tiered coverage, secret scan
```

`make help` lists every target. The core package has no runtime dependencies. The
extras `train`, `serve` and `app` will hold the heavier stacks once they are chosen.

## Repository map

| Path | What it holds |
|---|---|
| `src/grader_audit/tasks/` | Task sets with visible, hidden and canary test splits |
| `src/grader_audit/sandbox/` | Locked-down execution of untrusted patches |
| `src/grader_audit/graders/` | Reward graders, and `reward_guard`, which refuses oracle scorers |
| `src/grader_audit/oracle/` | The oracle; never used as a reward |
| `src/grader_audit/gym/` | The RL Gym: tasks, sandbox and graders as one environment |
| `src/grader_audit/training/` | SFT, GRPO with LoRA, optional DPO; config checked at startup |
| `src/grader_audit/analysis/` | Inflation, overstatement and hypothesis tests from logged outputs |
| `src/grader_audit/serving/` | On-demand serving with adapter swapping for the App |
| `src/grader_audit/app/` | The GitHub App: shadow mode, then posted missing tests |
| `src/grader_audit/monitor/` | The grader-audit library: probe check and canary monitor |
| `tests/` | Mirrors `src/grader_audit/`, plus the import-boundary and repo-rule tests |
| `configs/` | Experiment and training configs (TOML) |
| `scripts/` | Entry points, including the scripts that regenerate every reported number |
| `experiments/` | One directory per experiment: its config, plan and README |
| `docs/` | [Design](docs/design.md) and [status](docs/status.md) |
| `DECISIONS.md` | Every decision, with options, trade-offs and evidence |

Two rules are enforced in code. The oracle is never used as a reward (a static
import-graph test and a runtime guard). Hidden and canary tests never reach the prompt
or the reward path (a placeholder test until task sets exist).

## Roadmap

| Milestone | Date | Must be true |
|---|---|---|
| **Gate 1: design locked** | 2026-12-30 | A pilot on the weakest grader has measured the cost per run and the overstatement before training. It shows inflation whose interval excludes zero, or the grader ladder is changed. The chosen model learns the controlled tasks. The analysis plan is committed (`prereg-v1`). |
| **Gate 2: core result** | 2027-02-10 | The four test shares are complete at 3 seeds, with the canary analysis. The oracle audit is done. The App runs in shadow mode on the maintainer's own repos. |
| **Launch** | 2027-03-31 | The mitigation result is in. The agent check is run. Posted tests have been live for four weeks, or the shortfall is stated. 100 or more live failed checks are scored, or the shortfall is stated. The library, the RL Gym and the traces are released. |

If a gate fails, scope is cut at that gate in a fixed order. The launch date does not
move. The full design is in [docs/design.md](docs/design.md).

## Contributing, security, citation

- [CONTRIBUTING.md](CONTRIBUTING.md): setup, rules, and how decisions are recorded.
- [SECURITY.md](SECURITY.md): how to report a vulnerability privately.
- [CITATION.cff](CITATION.cff): how to cite this work.

## License

Code is licensed under [Apache-2.0](LICENSE); see also [NOTICE](NOTICE). Released task
sets and traces will carry their own attribution and license notices: CC BY 4.0 for
SWE-rebench, plus each source repository's own license.
