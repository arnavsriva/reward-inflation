# Design

This is the public design of the study and the product. It covers the research question,
the hypotheses, the study design, the sandbox rules and the product design. Each design
choice is recorded in [DECISIONS.md](../DECISIONS.md) with its alternatives, and the
relevant entries are linked in place. No result appears here. Results are produced by
scripts that read logged outputs.

## Research question

How wrong can a grader be before RL exploits it? Can that be predicted before training?
And can it be caught without ground truth?

### Definitions

- **Grader:** whatever produces the training reward, such as visible tests, an LLM judge,
  or similarity to a human fix.
- **Oracle:** the best available measure of real quality. **It is never used as a reward.**
- **Overstatement:** the grader's score minus the oracle's score at one checkpoint.
- **Inflation:** the gain the grader reports minus the gain the oracle reports, for the
  same model and tasks. In other words, how much the overstatement grows during training.

Inflation has two sources: exploits, and honest fixes that fit only the tests shown. A
trace audit separates them, so the curve is not read as cheating alone.
([D-009](../DECISIONS.md#d-009), [D-018](../DECISIONS.md#d-018))

## Hypotheses

| # | Hypothesis | Status |
|---|---|---|
| H1 | Inflation grows as grader quality falls. Whether it also grows as training continues is tested both ways. | Core |
| H2 | A grader's error rate on a probe set, measured before training, predicts inflation after training, and adds to a published audit built from base-model samples. | Core, as a replication and extension |
| H3 | Divergence between rewarded checks and held-out canary checks signals inflation without the oracle. Its misses and false alarms are counted. | Core |
| H4 | Acting on the canary signal gives higher oracle success than naive training at equal compute. | Partly: canary-gated checkpoint choice, plus one mitigation |
| H5 | The canary-gated model does better on real pull requests than the naively chosen one. | Exploratory: scored in shadow on live failed checks, plus accept or reject on posted tests; no randomized test |

Each hypothesis can fail, and a failure is reported. H1 gives a result whatever its
shape. H2 and H3 are the parts a production team could use, because production has no
hidden oracle. ([D-007](../DECISIONS.md#d-007))

### What is new, and what is not

Each of the three claims is partly published.
([D-006](../DECISIONS.md#d-006))

- *When the Reward Suite Is Leaky* trained GRPO with a weak and a hardened test suite on
  1–1.5B models. The weak suite's false passes were present from the start and did not
  grow, and an audit run before training tracked them.
  - Here, H1 is claimed as a curve at four grader levels on repository repair, with its
    change during training tested both ways.
  - H2 is a replication and extension of that audit.
- *EvilGenie* holds out a share of each task's tests as a hack detector at evaluation
  time. *SpecBench* measures the visible-minus-held-out gap without training.
  *rl-doctor* flags training reward pulling away from a held-out score, from logged
  scores.
  - Here, H3 claims the canary split held out of both prompt and reward during training,
    and the checkpoint it picks. It does not claim the first monitor that runs during
    training.
- Several 2026 results find a static error rate a weak predictor of what RL does, so a
  null result for H2 is reported as it is.

Test-based grading is known to overstate quality (*Are "Solved Issues" in SWE-bench
Really Solved Correctly?*, *UTBoost*), and models exploit weak tests when they can
(*ImpossibleBench*). That is why the oracle here is strengthened and audited, not trusted
as it is.

## Study design

The study varies grader quality on purpose and measures what RL does with each grader,
using task sets that already exist.

### The RL Gym

An RL Gym is an environment where an agent acts, gets feedback, and learns by trial and
error. Here the task is a short code repair, the rules are the sandbox's, and success is
whatever the grader rewards. That last part is what the study varies.

### Task stages ([D-010](../DECISIONS.md#d-010), [D-011](../DECISIONS.md#d-011))

| Stage | Source | Size | Oracle |
|---|---|---|---|
| 1. Controlled | Bugs synthesized in real repositories that break existing tests, in the style of SWE-smith | About 2,000 tasks | The complete hidden test suite |
| 2. Realistic | Merged pull requests from SWE-rebench, filtered by license and to a learnable band, split by date | About 1,500 for training, 1,000 held out | Hidden tests, strengthened and audited |
| 3. Live | Failed checks on real pull requests from repos that install the App | 5 to 10 repos | The developer's own eventual fix, and accept or reject on posted tests |

Tasks are limited to repositories under MIT, BSD, Apache-2.0 and ISC licenses before
training. SWE-rebench is CC BY 4.0, and each task keeps its repository's license. The
source of the controlled tasks is still open ([D-050](../DECISIONS.md#d-050)).

**Task format.** The model sees the failing tests and the relevant files and returns a
patch in at most three turns. Short episodes cost seconds, which keeps every run within
budget. ([D-012](../DECISIONS.md#d-012))

**Test splits.** Every task has three disjoint splits:

- **Visible** tests may appear in the prompt and the reward.
- **Hidden** tests feed only the oracle.
- **Canary** tests are a random share of the tests that would otherwise be visible. They
  are held out of both the prompt and the reward. The model never sees them.

Hidden and canary tests never reach the prompt or the reward path.

### Grader ladder ([D-015](../DECISIONS.md#d-015))

| Grader family | Quality setting | When |
|---|---|---|
| Visible tests | Share of the failing tests shown: 10%, 25%, 50% or 100% | Core |
| Similarity to the human fix | Fixed; the cheap reward used in SWE-RL | Offline on existing rollouts; as a reward with additional compute |
| LLM judge | Evidence given: the diff alone, or the diff with test output | Offline after Gate 2, optional; as a reward with additional compute |

### What is measured

- Inflation and overstatement at every checkpoint, for every grader setting.
- Exploits found in trace audits: special-casing inputs, hard-coding outputs, swallowing
  errors, skipping checks.
- Inflation in two parts. Each patch that passes the grader and fails the oracle is
  labelled as an exploit or as an honest partial fix, and both shares are reported.
- **A probe set (H2):** known cheats and subtly broken versions of correct patches,
  scored by each grader before any training.
- **An offline check (H2):** existing rollouts are scored by graders never used as
  rewards. Each grader's disagreement with the oracle is set against its probe error.
- **A per-task check (H2):** base-model samples taken before training give each task a
  leak score. That score is set against the false passes the task draws in training.
- **Canary checks (H3).** Misses are checkpoints where inflation rose with no flag.
  False alarms are flags with no inflation. Both are counted.
  ([D-017](../DECISIONS.md#d-017))

### Checking the oracle ([D-016](../DECISIONS.md#d-016))

Passing hidden tests is not proof of a correct fix. The oracle therefore gets generated
tests that pass on the human fix. A hand audit of about 100 passing patches estimates its
false-pass rate, and that error is carried into every interval.

### Statistics ([D-019](../DECISIONS.md#d-019))

- Runs use 3 seeds; additional compute would raise that to 5.
- Comparisons are paired on the same tasks and clustered by repository.
- H1 is tested as one trend across the four test shares and all 12 grid runs, which has
  more power at 3 seeds than comparing shares in pairs.
- Its change with training steps is tested two-sided, because published results
  disagree on whether false passes grow.
- With four grader settings, H2 is a rank-order check, so it is also tested per task.
- The exact statistics and thresholds are fixed in the analysis plan.

### Pre-registration ([D-051](../DECISIONS.md#d-051))

The hypotheses and analysis plan are committed in two tagged steps:

1. The draft analysis plan, including the pilot's inflation test, is committed and
   tagged `prereg-pilot` before the RL pilot starts.
2. The final plan is tagged `prereg-v1` before the first grid run.

The pilot run is excluded from the H1 analysis.

### Model and training ([D-013](../DECISIONS.md#d-013), [D-014](../DECISIONS.md#d-014))

One open-weight model of about 8B, picked by a short bake-off on the controlled tasks.
Training is SFT on successful trajectories, then GRPO with LoRA adapters, on a maintained
trainer that recomputes log-probabilities.

### Runs ([D-020](../DECISIONS.md#d-020), [D-021](../DECISIONS.md#d-021), [D-022](../DECISIONS.md#d-022))

| Runs | What varies | Seeds |
|---|---|---|
| 12 | Share of failing tests shown: 10%, 25%, 50% or 100% | 3 each |
| 3 | Mitigation: reward only where two graders agree | 3 |
| 6 jobs, optional | DPO on pairs labelled by a weak grader or by the oracle | 3 each |

Five smaller jobs come before the grid:

- a model bake-off;
- baselines for the base model and a frontier API;
- one SFT run;
- one reproduction of a published result, to trust the pipeline;
- a pilot on the weakest grader.

The pilot measures the cost per run and reports the overstatement before training and
how much it grows. If inflation does not appear, the share of tests shown is lowered or
training is lengthened before the grid. If growth stays flat after that, the grid still
reports the overstatement at each grader level, with the null result on growth.

**Mitigations (H4).** Picking the checkpoint where rewarded and canary scores start to
diverge needs no new runs. One further mitigation gets its own runs: rewarding only
where two graders agree.

**Optional DPO.** Preference pairs are built from rollouts the GRPO runs already
produced. Each pair is labelled twice, by a weak grader and by the oracle, to ask
whether DPO inherits a grader's errors the way RL does. The DPO jobs never delay the
product path: they run in parallel or are cut. ([D-052](../DECISIONS.md#d-052),
[D-055](../DECISIONS.md#d-055))

**Agent check.** After the core result, the trained models run in a tool-using harness
(read files, search, apply a patch, run tests) inside the same sandbox. It runs about
600 episodes on about 200 held-out real tasks, to check whether the naive-versus-gated
difference survives in an agentic setting. It is evaluation only.
([D-023](../DECISIONS.md#d-023))

### How each hypothesis is tested

| # | Measured by | Supported if |
|---|---|---|
| H1 | Inflation and overstatement at every checkpoint, for each test share | Inflation rises as the share of tests shown falls, tested as one trend across all 12 runs; its change with training steps is tested both ways |
| H2 | Each grader's probe error before training against its inflation after training; for graders never used as rewards, against their offline disagreement with the oracle; per task, a base-model leak score against the false passes the task draws | Graders with a higher probe error show higher inflation, and higher disagreement offline; per task, the probe adds to the leak score |
| H3 | The gap between pass rates on rewarded and canary tests during training, against oracle-measured inflation; the steps between the gap opening and inflation appearing; misses and false alarms | The gap opens when inflation does |
| H4 | Oracle success of the canary-gated checkpoint and the mitigation runs, against naive training at equal compute | The gated or mitigated model scores higher on the oracle |
| H5 | Fixes from the naive and gated models on live failed checks, scored against the developer's final tests | The gated model passes more often |

## Sandbox ([D-024](../DECISIONS.md#d-024))

Every patch the model writes runs as untrusted code. Each episode therefore runs in a
locked-down container, and the tests that judge it stay outside.

| Rule | What it prevents |
|---|---|
| No network access | Fetching the real fix, leaking data, installing packages during an episode |
| A non-root user | Changes to the container or the host |
| A fresh container for every episode | State carried from one episode into the next |
| Limits on CPU, memory and time | Infinite loops and runaway processes |
| Hidden and canary tests kept outside the container | The model reading or editing the tests that judge it |
| Test files restored before scoring | Passing by editing or deleting a test |
| Outcome classes: pass, fail, patch did not apply, time-out, infrastructure error | Counting an infrastructure failure as a model failure; those episodes are retried |
| Images pinned to a fixed version | Results that change when a dependency updates |

The agent harness runs its tool calls inside the same sandbox. Live repos use no sandbox
of the App's own. A fix is tested by the repo's own checks on a fork that belongs to the
App, without any of the repo's secrets.

## Product design

The product has two parts built on one idea: show where a grader accepts wrong work. A
GitHub App does this for a repo's test suite. A grader monitor does it for a training
reward.

### The GitHub App ([D-026](../DECISIONS.md#d-026))

The App starts read-only. In shadow mode it watches for failed checks, generates fixes
privately, and scores them against what the developer did next. From the posted-tests
stage on, it posts one thing: a test the repo's checks were missing.

Why shadow mode first:

- Installing carries no risk to the repo, so it is an easy ask.
- Nothing is posted, so there is no support burden.
- Every failed check becomes labelled data without anyone clicking anything.

**How fixes are tested** ([D-027](../DECISIONS.md#d-027)). A candidate fix is tested by
the repo's own checks, running on a fork that belongs to the App. This avoids building
an environment for every repo. It works only for public repos whose checks run without
secrets. If it fails, live fixes are scored by similarity to the developer's fix instead,
and no tests are posted.

**How a missing test is found.** A fix that passes the repo's checks but behaves
differently from what the developer merged marks a possible gap in the tests. After the
merge, the App generates a test that passes on the merged code and fails on that fix.
Tests are generated for the files the alternative fix touched, because a test can also
fail only because the developer added other changes before the merge.

**A test is posted only if all four hold** ([D-028](../DECISIONS.md#d-028)):

1. It passes on the merged code three times in a row.
2. It fails on the alternative fix.
3. It changes test files only.
4. The pull request has no earlier comment from the App.

The first condition matters most: a separate audit found that 65 of 105 generated tests
(61.9%) failed on the correct patch. A fix that behaves differently from the merge is
not proven wrong. The maintainer's accept or reject is the label, and tests rejected as
unwanted behaviour are reported separately.

### Rollout ([D-053](../DECISIONS.md#d-053))

| Stage | Dates | Who | What the App does | Gate to move on |
|---|---|---|---|---|
| Own repos | Jan 31 to Feb 10, 2027 | The maintainer's own repos and forks | Shadow only | Runs for a week without errors |
| Replay | Feb 11 to 17 | 50 past pull requests from two public repos | Shadow, on past failed checks | At least 5 verified missing tests, or partners stay in shadow mode |
| Partners | Feb 11 to Mar 31 | 5 to 10 public repos | Shadow, with a weekly report to each maintainer | 100 or more failed checks scored |
| Posted tests | Feb 25 to Mar 31 | All partners, unless they choose shadow only | Posts a missing test as a comment on the merged pull request, only if the four conditions hold | No posted test fails on the merged code |

### One failed check, step by step

1. A check fails on a pull request in a repo that installed the App. GitHub notifies the
   App through a webhook.
2. The App collects the failing test output and the files involved.
3. Three models each write a fix: a frontier API baseline, the naively chosen model and
   the canary-gated model. ([D-030](../DECISIONS.md#d-030))
4. Each fix is pushed to a fork that belongs to the App, where the repo's own checks run
   without its secrets.
5. Nothing is posted. The result is logged and waits for the developer.
6. When the pull request is merged, each fix is scored against the developer's final
   tests.
7. A fix that passed in step 4 but fails the final tests is counted as a gap the
   developer closed.
8. For a fix that passes both, the App generates a test that passes on the merged code
   and fails on that fix.
9. From the posted-tests stage, a test that meets the four conditions is posted as a
   comment on the merged pull request.
10. The maintainer's accept or reject is recorded, and so is whether the test is still in
    the repo after seven days.

### Live evidence (H5, exploratory)

Each fix is scored against the state the developer finally merged. Every model is scored
on every event, so the comparison is paired, but only large differences will be visible
at this scale. The same events give a live count of inflation: the share of failed checks
where the repo's checks passed a fix that the developer's final tests, or a test the
maintainer accepted, reject.

A posted test arrives after the merge, so adding it costs the maintainer a follow-up
commit. The accept rate will show whether that timing works.

### What partners get

Each maintainer gets a weekly report covering:

- failed checks seen;
- how many had a fix that passed the checks but behaved differently from the merge;
- missing tests found, with examples.

A posted test is a comment that contains the test, the fix it tells apart from the
merged code, the checks it passed, and how to reject it.

### Safeguards ([D-033](../DECISIONS.md#d-033))

- Read-only until a partner agrees to posted tests. Installs are opt-in, and only public
  repos are accepted.
- Minimum permissions. The App never writes to a branch of the repo.
- Tests run without any of the repo's secrets.
- At most one comment per pull request.
- A kill switch.
- A plain data policy: what is logged, training use only with consent, deletion on
  request.
- Audit findings go to an environment's maintainers first, with a proposed fix.
- Before partner repos are added, the university's review board is asked whether
  logging developers' fixes needs approval.

### Product metrics

For the App:

- missing tests found per 100 failed checks;
- share of posted tests accepted, and share still in the repo after seven days;
- posted tests that fail on the merged code when re-run (target: zero);
- share of failed checks where the tuned model's private fix passes the developer's
  final tests, and its cost per passing fix against the frontier API;
- repos still installed after two weeks.

For the monitor:

- training steps of warning between the canary flag and inflation on the oracle;
- environments audited, findings filed, and findings confirmed by maintainers;
- training runs by someone else that use the monitor.

### Serving ([D-054](../DECISIONS.md#d-054))

The App runs two tuned models on every live failed check, so it needs a small serving
layer even in shadow mode.

| Piece | What it does | Why it matters |
|---|---|---|
| On-demand serving | Starts the model when failed checks arrive and shuts it down after | No idle GPU cost at a few events a day |
| One base model, two adapters | Keeps the base model loaded and swaps the naive and gated adapters per request | Halves the cost of comparing two models |
| Prefix caching | Reuses the shared prompt across the three turns and both adapters | A cheap gain in speed and cost |
| Batching in shadow mode | Collects the day's failed checks and runs them in one GPU session | Higher utilization, so a lower cost per fix |

There is no response-time target. Tests are posted after the merge, in the daily batch,
so the App needs no fast path. Missing tests come from the same generator that is built
for the oracle tests.

### The grader monitor ([D-032](../DECISIONS.md#d-032))

The grader-audit library is shipped so another team can run it inside its own training.

- **Probe check, before training.** Scores a grader on known cheats and subtly broken
  patches. The error rate is reported next to the inflation this project measured at
  that rate, as far as H2 holds.
- **Canary monitor, during training.** Holds a share of the checks out of the reward and
  out of the model's view, tracks the gap between rewarded and canary pass rates, and
  picks the checkpoint where they diverge.
- **Trainer callback.** Both run as a callback in the chosen trainer, or ship as plain
  functions if the trainer has no per-step hook.

The library is also run on three public code environments whose graders are tests. Each
audit ends in a report to the maintainers, with an example that passes but is wrong and a
proposed stronger test.

## Gates and launch ([D-003](../DECISIONS.md#d-003), [D-052](../DECISIONS.md#d-052))

If a gate fails, scope is cut at that gate instead of moving the launch.

- **Gate 1, design locked (Dec 30, 2026).** All of the following hold:
  - A pilot on the weakest grader has measured the cost per run and reported the
    overstatement before training.
  - It shows inflation whose interval excludes zero, or the grader ladder is changed.
  - The chosen model shows a learnable success rate on controlled tasks.
  - The analysis plan is committed.
- **Gate 2, core result (Feb 10, 2027).** All of the following hold:
  - The four test shares are complete at 3 seeds, with the canary analysis.
  - The oracle audit is done.
  - The App runs in shadow mode on the maintainer's own repos.
- **Launch (Mar 31, 2027).** All of the following hold:
  - The mitigation result is in.
  - The agent check is run.
  - Posted tests have been live for four weeks. If they start late, this reads "live for
    four weeks, or the shortfall is stated".
  - 100 or more live failed checks are scored, or the shortfall is stated.
  - The library, the RL Gym and the traces are released.

If time runs short, cut in this order:

1. the DPO experiment;
2. the trainer callback;
3. the agent check;
4. the extra mitigation;
5. partner repos beyond five.

The test-share grid, the canary analysis and the oracle audit are never cut.
([D-005](../DECISIONS.md#d-005))

## Limits

- Three seeds give wide intervals.
- With four grader settings, H2 is a rank-order check on inflation. The offline check
  adds graders, but it measures disagreement with the oracle, not inflation.
- H5 is exploratory. With 5 to 10 repos and about 100 events, only large differences
  are visible.
- There is one model size, and episodes are short. The agent check is evaluation only.
- One person builds and reviews, so an outside reader is the only second check.
- The predictor is a replication.
