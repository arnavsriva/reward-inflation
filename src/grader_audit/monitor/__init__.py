"""The grader-audit library: catch reward inflation without ground truth.

* Probe check, before training: score a grader on known cheats and subtly
  broken patches.
* Canary monitor, during training: hold a share of the checks out of the
  reward and out of the model's view, track the gap between rewarded and
  canary pass rates, and pick the checkpoint where they diverge.

Both ship as a callback for the chosen trainer, or as plain functions that
read logged pass rates. The canary monitor reads canary results; it never
feeds them back into the reward.
"""
