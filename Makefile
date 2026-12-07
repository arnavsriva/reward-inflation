# Developer entry points. CI runs `make check` (DECISIONS.md D-063 to D-067).
.DEFAULT_GOAL := help
SHELL := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c

UV  := uv
RUN := $(UV) run --locked --extra dev

# Coverage tiers (DECISIONS.md D-064). Tier 1 is the reward path; tier 2 is the rest.
# Branch data is collected for every file, so each percentage counts lines and branches.
TIER1 := */grader_audit/tasks/*,*/grader_audit/sandbox/*,*/grader_audit/graders/*,*/grader_audit/oracle/*,*/grader_audit/gym/*
TIER1_MIN := 90
TIER2_MIN := 80

.PHONY: help install hooks lint format typecheck test secrets check clean

help: ## List targets
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  %-10s %s\n", $$1, $$2}'

install: ## Create .venv from uv.lock with the dev extra
	$(UV) sync --locked --extra dev

hooks: install ## Install the pre-commit hooks into .git/hooks
	$(RUN) pre-commit install

lint: ## Ruff lint and format check
	$(RUN) ruff check .
	$(RUN) ruff format --check .

format: ## Apply ruff fixes and formatting
	$(RUN) ruff check --fix .
	$(RUN) ruff format .

typecheck: ## mypy --strict on src/
	$(RUN) mypy

test: ## pytest, then each coverage tier on its own
	$(RUN) coverage erase
	$(RUN) pytest --cov --cov-branch --cov-report=
	@echo "Coverage tier 1 (reward path, >= $(TIER1_MIN)% lines+branches):"
	$(RUN) coverage report --include='$(TIER1)' --fail-under=$(TIER1_MIN)
	@echo "Coverage tier 2 (everything else in src/, >= $(TIER2_MIN)% lines+branches):"
	$(RUN) coverage report --include='*/grader_audit/*' --omit='$(TIER1)' --fail-under=$(TIER2_MIN)

secrets: ## gitleaks over the full git history, through pre-commit
	$(RUN) pre-commit run --hook-stage manual gitleaks-history --all-files

check: lint typecheck test secrets ## Everything CI runs

clean: ## Remove caches and build output
	rm -rf .coverage .coverage.* coverage.xml htmlcov .pytest_cache .mypy_cache .ruff_cache build dist
	find . -name __pycache__ -type d -prune -not -path './.venv/*' -exec rm -rf {} +
