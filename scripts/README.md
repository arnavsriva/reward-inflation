# scripts

Command-line entry points. This includes the scripts that regenerate every reported
number from logged outputs.

No number is typed into a document by hand. Every table or figure in the write-up, the
status page or a pull request comes from a script here that reads logged outputs in
`runs/` or `outputs/` (both ignored by git). The launch requires one command that
rebuilds every headline table.

Each script needs a docstring, type hints and a test, like any module.
