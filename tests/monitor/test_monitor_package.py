import importlib


def test_monitor_package_imports_and_is_documented() -> None:
    module = importlib.import_module("grader_audit.monitor")
    assert module.__doc__ is not None
    assert module.__doc__.strip(), "grader_audit.monitor needs a docstring saying what it holds"
