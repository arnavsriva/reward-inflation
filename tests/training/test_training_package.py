import importlib


def test_training_package_imports_and_is_documented() -> None:
    module = importlib.import_module("grader_audit.training")
    assert module.__doc__ is not None
    assert module.__doc__.strip(), "grader_audit.training needs a docstring saying what it holds"
