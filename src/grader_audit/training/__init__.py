"""Post-training: SFT on successful trajectories, then GRPO with LoRA adapters.

Training uses a maintained trainer that recomputes log-probabilities. The
optional DPO comparison trains on preference pairs built from existing GRPO
rollouts.

Nothing reachable from this package may import ``grader_audit.oracle``. The
reward grader named in a training config is checked at startup by
``training.config``, and ``tests/training/test_oracle_boundary.py`` checks the
import graph.
"""
