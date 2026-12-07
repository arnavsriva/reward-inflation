## What and why

<!-- One or two sentences: what this changes and why. Link the issue if there is one. -->

**Decisions recorded:** <!-- D-NNN, D-NNN — or "none" -->

## Checklist

- [ ] `make check` passes locally.
- [ ] New modules have tests, type hints and docstrings.
- [ ] Every decision this change makes or changes has an entry in `DECISIONS.md` (superseding, not editing, any older entry).
- [ ] Nothing reachable from `training/` imports `oracle/`, and no oracle scorer can reach the reward path.
- [ ] Hidden and canary tests do not reach the prompt or the reward path.
- [ ] No number in a document was typed by hand; any reported number comes from a script that reads logged outputs.
- [ ] No secrets, datasets, model weights or large files are added.
- [ ] Commit messages follow Conventional Commits.

## Notes for the reviewer

<!-- Anything in the design that looked wrong or out of date, and what you did about it. -->
