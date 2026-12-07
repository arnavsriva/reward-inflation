"""grader_audit: measure when a training reward stops tracking real quality.

The package is organised by the stages of the study described in
``docs/design.md``:

* ``tasks`` builds task sets with visible, hidden and canary test splits.
* ``sandbox`` runs untrusted patches in locked-down containers.
* ``graders`` produces training rewards. It never uses the oracle.
* ``oracle`` measures real quality. It is never used as a reward.
* ``gym`` assembles tasks, sandbox and graders into an RL environment.
* ``training`` runs SFT, GRPO with LoRA, and the optional DPO comparison.
* ``analysis`` computes inflation and tests the hypotheses from logged outputs.
* ``serving`` runs tuned models on demand for the GitHub App.
* ``app`` is the GitHub App that runs in shadow mode and posts missing tests.
* ``monitor`` is the grader-audit library: probe check and canary monitor.

Two rules hold everywhere: the oracle is never used as a reward, and hidden
and canary tests never reach the prompt or the reward path.
"""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__: str = version("grader-audit")
except PackageNotFoundError:  # pragma: no cover - only when running from an uninstalled checkout
    __version__ = "0.0.0+unknown"

__all__ = ["__version__"]
