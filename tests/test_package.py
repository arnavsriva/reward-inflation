import grader_audit


def test_version_is_a_string() -> None:
    assert isinstance(grader_audit.__version__, str)
    assert grader_audit.__version__


def test_top_level_package_does_not_import_subpackages() -> None:
    # Importing the package must stay cheap and must never load the oracle.
    import subprocess
    import sys

    code = (
        "import sys, grader_audit; "
        "print(sorted(m for m in sys.modules if m.startswith('grader_audit.')))"
    )
    result = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=True
    )
    assert result.stdout.strip() == "[]"
