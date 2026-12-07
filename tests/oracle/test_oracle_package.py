import importlib


def test_oracle_package_imports_and_is_documented() -> None:
    module = importlib.import_module("grader_audit.oracle")
    assert module.__doc__ is not None
    assert module.__doc__.strip(), "grader_audit.oracle needs a docstring saying what it holds"
