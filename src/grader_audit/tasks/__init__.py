"""Task sets for short code repairs, with visible, hidden and canary test splits.

Three stages, all built from existing task sources:

1. Controlled: bugs synthesized in real repositories that break existing
   tests (SWE-smith style). The oracle is the complete hidden test suite.
2. Realistic: merged pull requests from SWE-rebench, filtered by license and
   to a learnable band, and split by date into training and held-out sets.
3. Live: failed checks on real pull requests from repos that install the App.

Every task carries three disjoint test splits. Visible tests may appear in the
prompt and the reward. Hidden tests feed only the oracle. Canary tests are a
random share of the tests that would otherwise be visible; they are held out
of both the prompt and the reward and are read only by ``monitor``.

Rule: hidden and canary tests never reach the prompt or the reward path.
"""
