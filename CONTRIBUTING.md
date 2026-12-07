# Contributing

Thanks for your interest. This is a research project with a small surface, and changes
are reviewed against the rules below.

## Setup

```sh
make install   # uv sync --locked --extra dev (installs Python 3.12 if needed)
make hooks     # pre-commit: ruff, mypy, gitleaks, large-file check
make check     # what CI runs; must pass before a change is ready
```

`make help` lists every target. Use `uv add` (or `uv add --optional <extra>`) to change
dependencies, so that `uv.lock` stays in step. Never edit the lockfile by hand.

## Rules

1. **Every decision goes into [DECISIONS.md](DECISIONS.md) in the same change as the
   code it affects.** Entries are append-only. A changed decision gets a new entry that
   supersedes the old one, and the old entry's status changes to `Superseded by D-NNN`.
   Each entry records ID, date, status, area, context, options considered (what each
   gives and costs), decision, why, trade-off accepted, revisit-if, and evidence.
   Fields that are not known say *not recorded*.
2. **Every new module comes with tests, type hints and docstrings.** mypy runs in strict
   mode on `src/`, and ruff enforces Google-style docstrings.
3. **Coverage floors** ([D-064](DECISIONS.md#d-064)): 90% on the reward path (`tasks`,
   `sandbox`, `graders`, `oracle`, `gym`) and 80% on the rest of `src/`, counting lines
   and branches. Every `# pragma: no cover` needs a reason, written as
   `# pragma: no cover - <reason>`.
4. **The oracle is never used as a reward.** Nothing reachable from
   `grader_audit.training` may import `grader_audit.oracle`. Oracle scorers subclass
   `oracle.base.OracleScorer`, and the reward path refuses them at startup.
5. **Hidden and canary tests never reach the prompt or the reward path.**
6. **No number is typed into a document by hand.** Results come from scripts in
   `scripts/` that read logged outputs.
7. **No secrets, datasets, model weights or large files in git.** Use `.env` (see
   `.env.example`) for credentials. Logged outputs go to `runs/` or `outputs/`, which
   are ignored.

## Commits and pull requests

- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/),
  for example `feat(graders): add visible-test grader`.
- Open a pull request against `main`. The template asks which decisions the change
  records. CI runs `make check` on every pull request.
- If something in the design looks wrong or out of date, say so in the pull request
  instead of working around it.
