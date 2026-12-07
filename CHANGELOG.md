# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project will use
[Semantic Versioning](https://semver.org/) from its first release.

## [Unreleased]

### Added

- Repository scaffold: the `grader_audit` package with documented subpackages for
  tasks, sandbox, graders, oracle, gym, training, analysis, serving, app and monitor,
  and mirrored tests.
- Tooling: uv with a lockfile, ruff, mypy (strict on `src/`), pytest with tiered
  coverage floors, pre-commit (ruff, mypy, gitleaks, large-file check), and a Makefile
  with `lint`, `typecheck`, `test`, `secrets` and `check`.
- CI: GitHub Actions runs `make check` on pull requests and on `main`.
- Oracle guards: a transitive import-boundary test, and a runtime marker guard that
  refuses an oracle scorer as the reward grader at startup.
- Documentation: README, design notes, status page, decision log, and contribution,
  security and citation files.
