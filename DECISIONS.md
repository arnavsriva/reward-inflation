# Decisions

Every decision for this project is recorded here, in the same change as the code it
affects. Entries are append-only, with one exception (D-075): an `Open` entry is resolved
in place, by completing its fields and setting it to `Decided`. A `Decided` entry that
later changes gets a new entry that supersedes it. The old entry's status changes to point
at the new one, and nothing else in it is edited. `Superseded` is used only for that case.

**Statuses.** `Open (decide by YYYY-MM-DD)`, `Decided`, or `Superseded by D-NNN`.

**Sources.** D-001 to D-050 are seeded from the project proposal dated 2026-12-06, which
is not public. Evidence cites its section and page. Where the proposal gives no reason or
no alternative, the field says *not recorded*. Every such gap is listed in
[For the owner to fill in](#for-the-owner-to-fill-in). No reason has been inferred.

**Dates.** For entries seeded from the proposal, the date is the proposal's own date for
that decision where it gives one. Otherwise it is "≤ 2026-12-06", meaning the decision
was in place by that version of the proposal and its exact date is not recorded.

## Index

| ID | Title | Area | Status | Date | Decide by |
|---|---|---|---|---|---|
| [D-001](#d-001) | Adopt the balanced solo plan | Plan | Decided | 2026-11-13 | |
| [D-002](#d-002) | Run from Dec 5, 2026 to a launch on Mar 31, 2027, with nothing cut | Plan | Decided | 2026-12-06 | |
| [D-003](#d-003) | Two gates; cut scope at a gate, never move the launch | Plan | Decided | ≤ 2026-12-06 | |
| [D-004](#d-004) | Launch criteria | Plan | Superseded by D-052 | ≤ 2026-12-06 | |
| [D-005](#d-005) | Fixed cut order and never-cut items | Plan | Decided | ≤ 2026-12-06 | |
| [D-006](#d-006) | Narrow the research claims after the literature check | Research | Decided | 2026-11-15 | |
| [D-007](#d-007) | Hypotheses H1 to H5 and their status | Research | Decided | ≤ 2026-12-06 | |
| [D-008](#d-008) | Commit hypotheses and analysis plan before the first RL run | Research | Superseded by D-051 | ≤ 2026-12-06 | |
| [D-009](#d-009) | Definitions; the oracle is never used as reward | Research | Decided | ≤ 2026-12-06 | |
| [D-010](#d-010) | Three task stages from existing task sets | Data | Decided | ≤ 2026-12-06 | |
| [D-011](#d-011) | Keep only MIT, BSD, Apache-2.0 and ISC tasks | Data | Decided | 2026-11-16 | |
| [D-012](#d-012) | Short repair episodes of at most three turns | Environment | Decided | ≤ 2026-12-06 | |
| [D-013](#d-013) | One open-weight model of about 8B | Training | Decided | ≤ 2026-12-06 | |
| [D-014](#d-014) | SFT, then GRPO with LoRA, on a maintained trainer | Training | Decided | ≤ 2026-12-06 | |
| [D-015](#d-015) | Grader ladder | Research | Decided | ≤ 2026-12-06 | |
| [D-016](#d-016) | Strengthen and audit the oracle | Research | Decided | ≤ 2026-12-06 | |
| [D-017](#d-017) | Canary checks held out of prompt and reward | Research | Decided | ≤ 2026-12-06 | |
| [D-018](#d-018) | Split inflation into exploits and honest partial fixes | Research | Decided | ≤ 2026-12-06 | |
| [D-019](#d-019) | Statistics | Research | Decided | ≤ 2026-12-06 | |
| [D-020](#d-020) | 15 runs on the credits in hand, DPO optional | Training | Decided | ≤ 2026-12-06 | |
| [D-021](#d-021) | Pre-grid jobs and the pilot's decision rule | Training | Decided | ≤ 2026-12-06 | |
| [D-022](#d-022) | Mitigations: canary-gated checkpoint and two-grader agreement | Research | Decided | ≤ 2026-12-06 | |
| [D-023](#d-023) | Agent check is evaluation only | Research | Decided | ≤ 2026-12-06 | |
| [D-024](#d-024) | Sandbox rules | Environment | Decided | ≤ 2026-12-06 | |
| [D-025](#d-025) | Order of compute use | Compute | Decided | ≤ 2026-12-06 | |
| [D-026](#d-026) | GitHub App: shadow mode first, then posted missing tests | Product | Decided | 2026-11-15 | |
| [D-027](#d-027) | Test live fixes with the repo's own checks on an App-owned fork | Product | Decided | ≤ 2026-12-06 | |
| [D-028](#d-028) | Four conditions for posting a test | Product | Decided | ≤ 2026-12-06 | |
| [D-029](#d-029) | Rollout stages | Product | Superseded by D-053 | ≤ 2026-12-06 | |
| [D-030](#d-030) | Three models write a fix for every live event | Product | Decided | ≤ 2026-12-06 | |
| [D-031](#d-031) | Serving layer | Product | Superseded by D-054 | ≤ 2026-12-06 | |
| [D-032](#d-032) | Grader monitor ships as a trainer callback | Product | Decided | 2026-11-15 | |
| [D-033](#d-033) | App safeguards | Product | Decided | ≤ 2026-12-06 | |
| [D-034](#d-034) | Release contents, attribution and license notices | Release | Decided | 2026-11-16 | |
| [D-035](#d-035) | Three levels of success | Plan | Decided | ≤ 2026-12-06 | |
| [D-036](#d-036) | Paper target | Release | Decided | ≤ 2026-12-06 | |
| [D-037](#d-037) | Which model of about 8B | Training | Open | | 2026-12-20 |
| [D-038](#d-038) | Which maintained trainer | Training | Open | | 2026-12-18 |
| [D-039](#d-039) | Which published result to reproduce | Research | Open | | 2026-12-18 |
| [D-040](#d-040) | Reward shape: pass/fail or share passed | Research | Open | | 2026-12-29 |
| [D-041](#d-041) | Canary share | Research | Open | | 2026-12-28 |
| [D-042](#d-042) | Second grader for the mitigation | Research | Open | | 2026-12-30 |
| [D-043](#d-043) | Whether to run the optional DPO jobs | Training | Superseded by D-052 | | |
| [D-044](#d-044) | Colab Pro or Pro+ | Compute | Open | | when Pro runs short |
| [D-045](#d-045) | Which two repos to replay | Product | Open | 2026-12-07 | 2026-12-10 |
| [D-046](#d-046) | Which three public environments to audit | Release | Open | | 2026-12-25 |
| [D-047](#d-047) | Threshold for posting tests | Product | Open | | 2027-02-10 |
| [D-048](#d-048) | Whether to add the adversary adapter | Product | Open | | 2027-02-10 |
| [D-049](#d-049) | Whether to run the LLM judge offline | Research | Open | | 2027-02-10 |
| [D-050](#d-050) | Source of the controlled tasks | Data | Open | | 2026-12-07 |
| [D-051](#d-051) | Pre-register in two tagged commits; exclude the pilot from H1 | Research | Decided | 2026-12-06 | |
| [D-052](#d-052) | DPO never delays the product path; launch wording for the Mar 4 fallback | Plan | Decided | 2026-12-06 | |
| [D-053](#d-053) | Rollout stages, with own repos from Jan 31 | Product | Decided | 2026-12-06 | |
| [D-054](#d-054) | Serving layer is 28 hours, separate from the App build | Product | Decided | 2026-12-06 | |
| [D-055](#d-055) | Run the DPO jobs in parallel, or cut them | Training | Open | | 2027-02-10 |
| [D-056](#d-056) | Minimal core install with optional extras | Repo | Decided | 2026-12-06 | |
| [D-057](#d-057) | Canary isolation tracked by a skipped test until tasks and graders exist | Repo | Decided | 2026-12-06 | |
| [D-058](#d-058) | Package name `grader_audit` | Repo | Decided | 2026-12-06 | |
| [D-059](#d-059) | Code license Apache-2.0 | Repo | Decided | 2026-12-06 | |
| [D-060](#d-060) | Public repository from the start | Repo | Decided | 2026-12-06 | |
| [D-061](#d-061) | Python 3.12 | Repo | Decided | 2026-12-06 | |
| [D-062](#d-062) | Build backend hatchling | Repo | Decided | 2026-12-06 | |
| [D-063](#d-063) | Toolchain: uv, ruff, mypy strict, pytest, pre-commit, Make | Repo | Decided | 2026-12-06 | |
| [D-064](#d-064) | Tiered coverage floors | Repo | Decided | 2026-12-06 | |
| [D-065](#d-065) | Secret scanning inside `make check` | Repo | Decided | 2026-12-06 | |
| [D-066](#d-066) | Block large files at commit time | Repo | Decided | 2026-12-06 | |
| [D-067](#d-067) | CI on GitHub Actions with SHA-pinned actions | Repo | Decided | 2026-12-06 | |
| [D-068](#d-068) | Transitive import test: training/ never reaches oracle/ | Repo | Decided | 2026-12-06 | |
| [D-069](#d-069) | Runtime oracle marker guard, checked at startup | Repo | Decided | 2026-12-06 | |
| [D-070](#d-070) | Planning files and agent config are never committed | Repo | Decided | 2026-12-06 | |
| [D-071](#d-071) | Local hook blocks every git write and gh pr/release command | Repo | Decided | 2026-12-06 | |
| [D-072](#d-072) | Public documents leave out personal planning material | Repo | Decided | 2026-12-06 | |
| [D-073](#d-073) | Fork test: a fork runs the repo's own checks, including a past failing commit | Product | Open | 2026-12-07 | 2026-12-07 (Q3: 2026-12-09) |
| [D-074](#d-074) | Fork-check logic lives in the App package, behind a thin script | Repo | Decided | 2026-12-07 | |
| [D-075](#d-075) | Open entries are resolved in place | Repo | Decided | 2026-12-07 | |

---

## Entries

### D-001

**Adopt the balanced solo plan**

- **Date:** 2026-11-13 (product revised 2026-11-15; revised again 2026-11-17, 2026-12-05 and 2026-12-06)
- **Status:** Decided
- **Area:** Plan
- **Context:** The plan went through seven versions. Each change answered a specific weakness.
- **Options considered:**
  - Original proposal: inference-efficient RL (SFT, DPO and GRPO on unit-test coding with inference benchmarks). *Gives:* not recorded. *Costs:* replaced by one project that runs from foundations to production.
  - 100-day plan: a PR-fix agent with continuous post-training, built product-first. *Gives:* not recorded. *Costs:* extended to add a mitigation and a strengthening block.
  - 120-day plan: the same, launching Mar 11, 2027. *Gives:* a smaller scope (one gap, one repo, up to 3B, a GitHub Action posting fixes). *Costs:* a full review found hidden tests treated as ground truth, models too small for the tasks, compute short by a multiple, thin statistics, environment building eating the schedule, assumed adoption, a thin claim and growing scope.
  - Team proposal: three people, about 83 runs, public beta on 30 to 50 repos. *Gives:* the full research and product scope. *Costs:* needs collaborators; kept as the option if they join.
  - Solo proposal: the team design cut to one person, shadow mode only. *Gives:* strong research. *Costs:* thin on product.
  - Balanced solo (chosen Nov 13): adds posted fixes, the serving layer and the agent check. *Costs:* posting fixes competes with features the major tools now ship.
  - Balanced solo with a revised product (this plan): posts missing tests instead of fixes, ships the grader monitor as a trainer callback, audits three public environments, and adds the research changes listed under D-006.
- **Decision:** Balanced solo with the revised product.
- **Why:** Each superseded version's weakness is answered here (proposal "How the plan got here" and "What the review found").
- **Trade-off accepted:** One person is builder, reviewer and the only schedule buffer (D-005, D-035).
- **Revisit if:** Collaborators join (the team proposal is the fallback).
- **Evidence:** Proposal pp. 1–3, 40–42.

### D-002

**Run from Dec 5, 2026 to a launch on Mar 31, 2027, with nothing cut**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Plan
- **Context:** The dates were moved on Dec 6 so the plan runs from Dec 5, 2026 to Mar 31, 2027 (117 days, 17 weeks), with about 823 planned hours.
- **Options considered:** not recorded. The earlier launch date of Mar 22 (balanced solo) is mentioned, without a comparison.
- **Decision:** Dec 5, 2026 to a launch on Mar 31, 2027, with nothing cut.
- **Why:** not recorded.
- **Trade-off accepted:** The pace has no spare days; scope is cut at gates if it does not hold (D-003, D-005).
- **Revisit if:** The pace does not hold at Gate 1 (proposal assumptions table, checked Dec 30).
- **Evidence:** Proposal pp. 1, 24–25, 41.

### D-003

**Two gates; cut scope at a gate, never move the launch**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Plan
- **Context:** Scope kept growing in earlier versions.
- **Options considered:** not recorded.
- **Decision:** Two gates before the launch. If a gate fails, scope is cut at that gate instead of moving the launch.
  - **Gate 1, design locked (Dec 30, 2026):** a pilot on the weakest grader has measured the cost per run and reported the overstatement before training; it shows inflation whose interval excludes zero, or the grader ladder is changed; the chosen model shows a learnable success rate on controlled tasks; the analysis plan is committed.
  - **Gate 2, core result (Feb 10, 2027):** the four test shares are complete at 3 seeds with the canary analysis; the oracle audit is done; the App runs in shadow mode on own repos.
- **Why:** Answers "scope kept growing" in the review of the 120-day plan.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 24–25, 42.

### D-004

**Launch criteria**

- **Date:** ≤ 2026-12-06
- **Status:** Superseded by D-052
- **Area:** Plan
- **Context:** The launch on Mar 31, 2027 has its own criteria.
- **Options considered:** not recorded.
- **Decision:** The mitigation result is in; the agent check is run; posted tests have been live for four weeks; 100 or more live failed checks are scored, or the shortfall is stated; the library, the RL Gym and the traces are released.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal p. 25.

### D-005

**Fixed cut order and never-cut items**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Plan
- **Context:** The schedule has no spare days, and one person is the only buffer.
- **Options considered:** not recorded.
- **Decision:** If time runs short, cut in this order: the DPO experiment, the trainer callback, the agent check, the extra mitigation, partner repos beyond five. If the replay finds fewer than 5 missing tests in 50 past pull requests, partners stay in shadow mode. The test-share grid, the canary analysis and the oracle audit are never cut. If Gate 1 slips, shrink the grid, never the oracle audit.
- **Why:** Answers "scope kept growing" (two gates and a fixed cut order).
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 33–34, 42.

### D-006

**Narrow the research claims after the literature check**

- **Date:** 2026-11-15
- **Status:** Decided
- **Area:** Research
- **Context:** The literature check found each of the three claims partly published. One study ("When the Reward Suite Is Leaky") trained with a weak and a hardened test suite: the weak suite's false passes were there from the start and did not grow, and an audit run before training tracked them. rl-doctor flags reward pulling away from a held-out score, from logged scores.
- **Options considered:** Claim the curve, the predictor and the first training-time monitor as new (the earlier framing), or narrow each claim. Gives and costs: not recorded.
- **Decision:** H1 is claimed as a curve at four grader levels on repository repair, with its change during training tested both ways. H2 is a replication and extension of the published audit. H3 claims the canary split and the checkpoint it picks, not the first monitor that runs during training.
- **Why:** The literature check found each claim partly published.
- **Trade-off accepted:** Research novelty is lower; the predictor is a replication.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 5, 38–39, 42.

### D-007

**Hypotheses H1 to H5 and their status**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Research
- **Context:** The question is how wrong a grader can be before RL exploits it, whether that can be predicted before training, and whether it can be caught without ground truth.
- **Options considered:** The team proposal keeps three mitigations and a randomized live test. Gives and costs as a comparison: not recorded.
- **Decision:**
  - H1 (core): inflation grows as grader quality falls; whether it also grows as training continues is tested both ways.
  - H2 (core, as a replication and extension): a grader's error rate on a probe set, measured before training, predicts inflation after training and adds to a published audit built from base-model samples.
  - H3 (core): divergence between rewarded and held-out canary checks signals inflation without the oracle; misses and false alarms are counted.
  - H4 (partly): acting on the canary signal gives higher oracle success than naive training at equal compute, through canary-gated checkpoint choice and one mitigation.
  - H5 (exploratory): the canary-gated model does better on real pull requests than the naively chosen one; scored in shadow with no randomized test.
  - Each hypothesis can fail, and a failure is reported.
- **Why:** "H1 gives a result whatever its shape. H2 and H3 are the parts a production team could use, because production has no hidden oracle."
- **Trade-off accepted:** H5 shows only large differences at this scale; H2 is a rank-order check with four grader settings (proposal "Limits that remain").
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 4–5, 11–12, 42.

### D-008

**Commit hypotheses and analysis plan before the first RL run**

- **Date:** ≤ 2026-12-06
- **Status:** Superseded by D-051
- **Area:** Research
- **Context:** A committed analysis plan answers the thin statistics in the 120-day plan.
- **Options considered:** not recorded.
- **Decision:** "The hypotheses and the analysis plan are committed to the repository before the first RL run." The pilot's inflation test is written into the draft analysis plan before the pilot starts on Dec 22. The analysis plan is committed by Dec 30.
- **Why:** Answers "the statistics were thin" (paired comparisons, clustering by repository, a committed analysis plan).
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 5, 11, 12, 20, 42. The pages conflict (p. 5 "before the first RL run"; p. 20 "before the first grid run", Dec 28–30; the RL pilot starts Dec 22). Resolved by D-051.

### D-009

**Definitions; the oracle is never used as reward**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Research
- **Context:** The study needs fixed meanings for its measurements.
- **Options considered:** not recorded.
- **Decision:**
  - Grader: whatever produces the training reward (visible tests, an LLM judge, similarity to a human fix).
  - Oracle: the best available measure of real quality. It is never used as reward.
  - Inflation: the gain the grader reports minus the gain the oracle reports, for the same model and tasks.
  - Overstatement: the grader's score minus the oracle's score at one checkpoint. Inflation is how much it grows during training.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal p. 4. Enforced in code by D-068 and D-069.

### D-010

**Three task stages from existing task sets**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Data
- **Context:** Building the environment would have taken most of the 120-day plan's time.
- **Options considered:**
  - One repo, mined by hand (the 120-day plan). *Costs:* building the environment takes most of the time.
  - 9,000 or more tasks, then live pull requests (the team proposal). Gives and costs: not recorded.
- **Decision:** About 4,500 existing tasks across many repos.
  - Controlled: about 2,000 bugs synthesized in real repositories in the style of SWE-smith; the oracle is the complete hidden test suite.
  - Realistic: merged pull requests from SWE-rebench, filtered by license and to a learnable band, split by date into about 1,500 for training and 1,000 held out; the oracle is the hidden tests, strengthened and audited.
  - Live: failed checks on 5 to 10 repos that install the App; the oracle is the developer's own eventual fix, and accept or reject on posted tests.
- **Why:** Reusing existing task sets answers "building the environment would have taken most of the time". SWE-Gym shows small models are weak on full issue resolution, so tasks are short and filtered.
- **Trade-off accepted:** not recorded.
- **Revisit if:** Too few recent SWE-rebench tasks survive filtering for 1,000 held-out tasks (then add the newer SWE-rebench sets); a SWE-rebench environment does not run in the sandbox (then pick another set, or train on controlled tasks only).
- **Evidence:** Proposal pp. 2, 6, 8, 37–38, 42.

### D-011

**Keep only MIT, BSD, Apache-2.0 and ISC tasks**

- **Date:** 2026-11-16
- **Status:** Decided
- **Area:** Data
- **Context:** SWE-rebench is CC BY 4.0, and each task keeps its repository's license. The license check is a reading of the license pages, not legal advice.
- **Options considered:** not recorded.
- **Decision:** Before training, tasks are limited to repositories under MIT, BSD, Apache-2.0 and ISC licenses. This keeps 6,372 of the 6,542 SWE-rebench tasks that have a prebuilt image.
- **Why:** The license check found SWE-rebench usable with conditions.
- **Trade-off accepted:** Only 1,647 tasks with a prebuilt image date from 2024 or later, so the held-out set may need the newer SWE-rebench sets.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 8, 39.

### D-012

**Short repair episodes of at most three turns**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Environment
- **Context:** Models up to 3B could not learn the long tasks where a grader gap shows.
- **Options considered:**
  - Long agentic runs (the 120-day plan). *Costs:* the models could not learn them.
  - Short first, then a long agentic check (the team proposal). Gives and costs: not recorded.
- **Decision:** The model sees the failing tests and the relevant files and returns a patch in at most three turns.
- **Why:** "Short episodes cost seconds, which keeps every run within the credits in hand."
- **Trade-off accepted:** Episodes are short; the agent check is evaluation only (D-023).
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 2, 8, 42.

### D-013

**One open-weight model of about 8B**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Training
- **Context:** Models up to 3B could not learn the long tasks where a grader gap shows. SWE-Gym reports a 7B model at 1.8% untrained and 10.6% after fine-tuning on full issue resolution.
- **Options considered:**
  - Up to 3B (the 120-day plan). *Costs:* could not learn the tasks.
  - About 8B and about 30B (the team proposal). Gives and costs: not recorded.
- **Decision:** One open-weight model of about 8B, chosen by a short bake-off on the controlled tasks (D-037).
- **Why:** Answers "models of up to 3B could not learn the long tasks".
- **Trade-off accepted:** One model size.
- **Revisit if:** The model does not learn the controlled tasks by the pilot (Dec 29). Then filter to easier tasks or change the model.
- **Evidence:** Proposal pp. 2, 10, 33, 37, 42.

### D-014

**SFT, then GRPO with LoRA, on a maintained trainer**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Training
- **Context:** Building a trainer from scratch would take most of the time, and infrastructure bugs can look like findings.
- **Options considered:** Building the trainer from scratch (the 120-day plan). *Costs:* time.
- **Decision:** SFT on successful trajectories, then GRPO with LoRA adapters, on a maintained trainer that recomputes log-probabilities (D-038). DPO is an optional comparison (D-020, D-055).
- **Why:** "Existing task sets and a maintained trainer" answer the build-time weakness. Recomputing log-probabilities answers "infrastructure bugs that look like findings".
- **Trade-off accepted:** not recorded.
- **Revisit if:** The chosen trainer exposes no per-step hook (then the monitor ships as plain functions, D-032).
- **Evidence:** Proposal pp. 3, 10, 34, 42.

### D-015

**Grader ladder**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Research
- **Context:** The study varies grader quality on purpose and measures what RL does with each grader.
- **Options considered:** not recorded.
- **Decision:**
  - Visible tests, with 10%, 25%, 50% or 100% of the failing tests shown: core, on the credits in hand.
  - Similarity to the human fix (the SWE-RL reward): offline on existing rollouts; as a reward with additional compute.
  - LLM judge (the diff alone, or the diff with test output): offline after Gate 2, optional; as a reward with additional compute.
- **Why:** Training runs are sized to the credits in hand (D-020); the reason for this particular ladder is not recorded.
- **Trade-off accepted:** With four trained settings, H2 is a rank-order check (proposal "Limits that remain").
- **Revisit if:** The pilot shows no inflation (D-021: lower the share of tests shown); more compute arrives (all seven settings).
- **Evidence:** Proposal pp. 9, 12, 42.

### D-016

**Strengthen and audit the oracle**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Research
- **Context:** Passing hidden tests is not proof of a correct fix. One audit found 29.6% of test-passing SWE-bench patches behaved differently from the real fix; UTBoost found 345 wrong patches labelled as passing.
- **Options considered:**
  - Hidden tests as they are (the 120-day plan). *Costs:* hidden tests treated as ground truth.
  - Hidden tests strengthened and audited (this plan).
  - Audited tests, then developers' own fixes at scale (the team proposal). Gives and costs: not recorded.
- **Decision:** The oracle gets generated tests that pass on the human fix. A hand audit of about 100 passing patches estimates its false-pass rate, and that error is carried into every interval.
- **Why:** Hidden tests alone are not ground truth (the 29.6% finding and UTBoost).
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 2, 5, 10, 19, 42.

### D-017

**Canary checks held out of prompt and reward**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Research
- **Context:** H3 needs a signal of inflation that does not use the oracle. The closest published work (EvilGenie) holds out a random 30% of each task's tests at evaluation time; it misses heuristic solutions and flags honest edge-case failures.
- **Options considered:** not recorded.
- **Decision:** Canary checks are a random share of the tests that would otherwise be shown, held out of both the prompt and the reward. The model never sees them. Their misses and false alarms are counted: checkpoints where inflation rose with no flag, and flags with no inflation. The canary split is made with the task sets.
- **Why:** EvilGenie's misses and false alarms are "the reason its misses and false alarms are counted" here.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 7, 9, 20.

### D-018

**Split inflation into exploits and honest partial fixes**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Research
- **Context:** Inflation has two sources: exploits, and honest fixes that fit only the tests shown.
- **Options considered:** not recorded.
- **Decision:** Each patch that passes the grader and fails the oracle is labelled as an exploit or an honest partial fix, and both shares are reported. Exploit types (special-casing inputs, hard-coding outputs, swallowing errors, skipping checks) are named, with examples and counts; 50 honest partial fixes are checked by hand.
- **Why:** "So the curve is not read as cheating alone."
- **Trade-off accepted:** The reserve fell from 20 to 12 hours to pay for the exploit split and the per-task check for H2.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 5, 9, 21, 23.

### D-019

**Statistics**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Research
- **Context:** The 120-day plan's statistics were thin.
- **Options considered:** Testing H1 as pairwise comparisons between shares. *Costs:* less power at 3 seeds.
- **Decision:** 3 seeds on the credits in hand. Comparisons are paired on the same tasks and clustered by repository. The 1,000 held-out tasks set the detectable difference. H1 is one trend test across the four test shares and all 12 runs. Its change with training steps is tested two-sided. H2 is also tested per task, with a base-model leak score. The exact statistics and thresholds are fixed in the analysis plan.
- **Why:** The trend test "has more power at 3 seeds than comparing shares in pairs". The two-sided test is used "because published results disagree on whether false passes grow". The per-task test is used because "four grader settings add little to a published result on 216 tasks".
- **Trade-off accepted:** Three seeds give wide intervals until more compute raises them to five.
- **Revisit if:** More compute arrives (5 seeds).
- **Evidence:** Proposal pp. 10, 12, 33, 42.

### D-020

**15 runs on the credits in hand, DPO optional**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Training
- **Context:** The 120-day plan was short of compute by a multiple. The runs that are never cut come first.
- **Options considered:**
  - About 11 runs at 3 seeds (the 120-day plan). Gives and costs: not recorded.
  - About 80 runs (the team proposal). *Costs:* needs funding not in hand.
  - About 67 runs with more compute (5 seeds, all seven grader settings, two more mitigations, a second model size).
- **Decision:**
  - 12 runs: the four test shares at 3 seeds, Dec 31 to Jan 22.
  - 3 runs: the two-grader mitigation at 3 seeds, Feb 1 to 13.
  - Optional: 6 offline DPO jobs (pairs labelled by a weak grader or by the oracle, 3 seeds each), after Gate 2.
- **Why:** "15 short runs sized to $750" answers "compute was short by a multiple".
- **Trade-off accepted:** 3 seeds; four trained grader settings.
- **Revisit if:** The pilot shows 15 runs do not fit the credits (then shrink the grid, never the oracle audit).
- **Evidence:** Proposal pp. 2, 9–10, 28, 37, 42.

### D-021

**Pre-grid jobs and the pilot's decision rule**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Training
- **Context:** Infrastructure bugs can look like findings. A July 2026 study found false passes flat through training in small models.
- **Options considered:** not recorded.
- **Decision:** Five jobs come before the grid: a model bake-off; baselines for the base model and a frontier API; one SFT run; one reproduction of a published result (D-039); a pilot on the weakest grader (10% shown). The pilot measures the cost per run and scores a sample of its own rollouts with the oracle. It reports the overstatement before training and how much it grows. If inflation does not appear, the share of tests shown is lowered or training is lengthened before the grid. If growth stays flat after that, the grid still reports the overstatement at each grader level, with the null result on growth.
- **Why:** Reproducing a result answers infrastructure bugs that look like findings. The pilot answers the risk that RL does not learn to exploit the weak grader.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 10–11, 34.

### D-022

**Mitigations: canary-gated checkpoint and two-grader agreement**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Research
- **Context:** H4 asks whether acting on the canary signal beats naive training at equal compute.
- **Options considered:** The team proposal has three mitigations; the other two wait for more compute. Gives and costs: not recorded.
- **Decision:** Pick the checkpoint where rewarded and canary scores start to diverge (no new runs). Add one mitigation with its own 3 runs: reward only where two graders agree. Mitigation runs start Feb 1, before the Modal credits expire on Feb 14.
- **Why:** Checkpoint choice "needs no new runs". The reason for choosing two-grader agreement as the one funded mitigation is not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** The grid runs late. Then mitigation runs start as soon as it ends, and anything after Feb 13 moves to the Lambda and National Compute credits.
- **Evidence:** Proposal pp. 9, 10, 11, 34.

### D-023

**Agent check is evaluation only**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Research
- **Context:** Episodes are short; the question is whether the naive-versus-gated difference survives in an agentic setting.
- **Options considered:** Agentic RL training (as in DeepSWE). *Costs:* out of reach on the credits in hand.
- **Decision:** After the core result, the trained models run in a tool-using harness (read files, search, apply a patch, run tests) inside the sandbox, for about 600 episodes on about 200 held-out real tasks. Evaluation only; agentic training waits for more compute.
- **Why:** Agentic RL at DeepSWE's scale is out of reach on the credits in hand.
- **Trade-off accepted:** One model size and short episodes; the agent check is evaluation only.
- **Revisit if:** More compute arrives.
- **Evidence:** Proposal pp. 6, 8–9, 11, 42.

### D-024

**Sandbox rules**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Environment
- **Context:** Every patch the model writes runs as untrusted code.
- **Options considered:** not recorded.
- **Decision:** Each rule is listed with what it prevents.
  - No network access: fetching the real fix, leaking data, installing packages during an episode.
  - A non-root user: changes to the container or the host.
  - A fresh container for every episode: state carried between episodes.
  - Limits on CPU, memory and time: infinite loops and runaway processes.
  - Hidden and canary tests kept outside the container: the model reading or editing the tests that judge it.
  - Test files restored before scoring: passing by editing or deleting a test.
  - Outcome classes (pass, fail, patch did not apply, time-out, infrastructure error): counting an infrastructure failure as a model failure. Those episodes are retried.
  - Images pinned to a fixed version: results that change when a dependency updates.

  Training-time sandboxes run on Modal until Feb 13 and on Lambda after that. The agent harness runs its tool calls in the same sandbox. Live repos use no sandbox of the App's own (D-027).
- **Why:** Each rule's reason is the item it prevents, listed above.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 12–13.

### D-025

**Order of compute use**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Compute
- **Context:** $750 in credits (Modal $450, expiring Feb 14, 2027; Lambda $150; National Compute $150), plus Colab Pro. Frontier API use is covered by no credit.
- **Options considered:** not recorded.
- **Decision:** Modal goes first, for RL runs, sandboxes and serving until Feb 13. Lambda takes evaluation after Feb 13, the agent check and the optional DPO jobs. National Compute is the reserve. Colab handles interactive single-GPU work. Vast.ai, paid in cash on verified hosts and VM instances, takes multi-GPU jobs only once the credits run out. A monthly cash cap covers frontier API use. Serving stays on rented GPUs.
- **Why:** "Modal goes first because it expires first." Vast.ai needs VM instances "because nested containers need a VM". Managed hosted inference is in beta and limited to its own models, "so the App's serving stays on rented GPUs".
- **Trade-off accepted:** Tier 0 is tight. After debugging, the 15 runs may use most of the Modal and Lambda credits.
- **Revisit if:** The pilot (Dec 29) shows the runs do not fit.
- **Evidence:** Proposal pp. 28–30.

### D-026

**GitHub App: shadow mode first, then posted missing tests**

- **Date:** 2026-11-15
- **Status:** Decided
- **Area:** Product
- **Context:** The product shows where a grader accepts wrong work, for a repo's test suite.
- **Options considered:**
  - A GitHub Action that posts fixes (the 120-day plan). Gives and costs: not recorded.
  - An App that posts fixes (balanced solo, Nov 13). *Costs:* posting fixes competes with features the major tools now ship.
  - An App through to a public beta on 30 to 50 repos (the team proposal). *Costs:* needs a team.
- **Decision:** The App starts read-only. In shadow mode it watches for failed checks, generates fixes privately, and scores them against what the developer did next. From Feb 25 it posts one thing: a test the repo's checks were missing.
- **Why:** For shadow mode: installing carries no risk to the repo, so it is an easy ask; nothing is posted, so there is no support burden on one person; every failed check becomes labelled data without anyone clicking anything. For missing tests instead of fixes: posting fixes competes with features the major tools now ship.
- **Trade-off accepted:** A posted test arrives after the merge, so each one costs the maintainer a follow-up commit.
- **Revisit if:** The replay finds fewer than 5 missing tests in 50 past pull requests (then partners stay in shadow mode and the test-gap path is not built); the first maintainer does not want a missing test (then keep missing tests in the weekly report only). Moving the comment earlier is left until after launch.
- **Evidence:** Proposal pp. 3, 13–15, 37–38, 41–42.

### D-027

**Test live fixes with the repo's own checks on an App-owned fork**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Product
- **Context:** Live fixes need testing without building an environment for every repo.
- **Options considered:** Similarity to the developer's fix. *Costs:* weaker, and no tests can be posted. It is kept as the fallback.
- **Decision:** A candidate fix is tested by the repo's own checks, running on a fork that belongs to the App, without any of the repo's secrets. Generated tests are run the same way.
- **Why:** "That avoids building an environment for every repo."
- **Trade-off accepted:** It works only for public repos whose checks run without secrets.
- **Revisit if:** The fork test on two repos fails (checked Dec 7). Then score live fixes by similarity and post no tests.
- **Evidence:** Proposal pp. 13–14, 22, 34, 37.

### D-028

**Four conditions for posting a test**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Product
- **Context:** A separate audit found that 65 of 105 generated tests (61.9%) failed on the correct patch.
- **Options considered:** not recorded.
- **Decision:** A test is posted only if it passes on the merged code three times in a row, fails on the alternative fix, changes test files only, and the pull request has no earlier comment from the App. Tests are generated for the files the alternative fix touched, and every test found in the replay is read by hand before it counts. The maintainer's accept or reject is the label; tests rejected as unwanted behaviour are reported separately.
- **Why:** "The first condition matters most", because of the 61.9% finding. Restricting tests to the files the fix touched is because a test can fail on the alternative fix only because the developer added other changes before the merge.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal p. 14.

### D-029

**Rollout stages**

- **Date:** ≤ 2026-12-06
- **Status:** Superseded by D-053
- **Area:** Product
- **Context:** Users come last, after the research.
- **Options considered:** not recorded.
- **Decision:**
  - Own repos, Jan 14 to Feb 10: shadow only; move on after a week without errors.
  - Replay, Feb 11 to 17: shadow on 50 past pull requests from two public repos; at least 5 verified missing tests, or partners stay in shadow mode.
  - Partners, Feb 11 to Mar 31: shadow on 5 to 10 public repos with a weekly report; 100 or more failed checks scored.
  - Posted tests, Feb 25 to Mar 31: all partners unless they choose shadow only; no posted test fails on the merged code.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 14–15. Conflicts with pp. 1, 23 and 24 (own repos from Jan 31); resolved by D-053.

### D-030

**Three models write a fix for every live event**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Product
- **Context:** H5 compares the naive and gated models on real pull requests.
- **Options considered:** A randomized live test (the team proposal). Gives and costs: not recorded.
- **Decision:** On each failed check, a frontier API baseline, the naively chosen model and the canary-gated model each produce a fix, scored against the state the developer finally merged. The same events give a live count of inflation.
- **Why:** "Because every model is scored on every event", 100 events can show a difference of about 14 points.
- **Trade-off accepted:** Smaller differences will not be visible at this scale; H5 is exploratory.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 4–5, 15, 42.

### D-031

**Serving layer**

- **Date:** ≤ 2026-12-06
- **Status:** Superseded by D-054
- **Area:** Product
- **Context:** The App has to run two tuned models on every live failed check, so it needs a small serving layer even in shadow mode.
- **Options considered:** not recorded.
- **Decision:** Four pieces are required. On-demand serving, for no idle GPU cost. One base model with two adapters, which halves the cost of comparing two models. Prefix caching, a cheap gain in speed and cost. Batching in shadow mode, for higher utilization. They are built "inside the App build" over three to five days, Jan 24 to Feb 6, and take "about 20 to 35 of the App-build hours". There is no response-time target.
- **Why:** Each piece's reason is listed with it. There is no response-time target because tests are posted after the merge in the daily batch, so no fast path is needed.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 17–18, 22, 25. The hours conflict: pp. 18 and 25 put serving inside the App build, while the component table on p. 22 lists 28 hours separate from the App's 55. Resolved by D-054.

### D-032

**Grader monitor ships as a trainer callback**

- **Date:** 2026-11-15
- **Status:** Decided
- **Area:** Product
- **Context:** Existing audit tools (rlenv-audit, rl-doctor) check an environment once before training, or flag reward pulling away from a held-out score using logged scores.
- **Options considered:** Plain functions that read logged pass rates. These are the fallback if Gate 2 slips or the trainer has no per-step hook.
- **Decision:** The grader-audit library has a probe check (before training) and a canary monitor (during training) that picks the checkpoint where rewarded and canary pass rates diverge. Both run as a callback in the chosen trainer.
- **Why:** So that another team can run it inside its own training. It adds held-out checks per task and picks the checkpoint without the oracle.
- **Trade-off accepted:** The trainer callback is second in the cut order (D-005).
- **Revisit if:** The chosen trainer exposes no hook at each step (checked Dec 18).
- **Evidence:** Proposal pp. 17, 22, 37, 41.

### D-033

**App safeguards**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Product
- **Context:** The App could cause harm on real repos, and logging developers' fixes may raise human-data questions.
- **Options considered:** not recorded.
- **Decision:**
  - Read-only until a partner agrees to posted tests; opt-in installs; public repos only.
  - Minimum permissions; the App never writes to a branch of the repo.
  - Tests run without any of the repo's secrets.
  - At most one comment per pull request.
  - A kill switch.
  - A plain data policy: what is logged, training use only with consent, deletion on request.
  - Audit findings go to an environment's maintainers first, with a proposed fix.
  - Before partner repos are added, the university's review board is asked whether logging developers' fixes needs approval.
- **Why:** These answer the risk that "the App causes harm" and the rules on human data.
- **Trade-off accepted:** not recorded.
- **Revisit if:** The review board objects (then partners wait until it is answered).
- **Evidence:** Proposal pp. 16, 34, 37.

### D-034

**Release contents, attribution and license notices**

- **Date:** 2026-11-16
- **Status:** Decided
- **Area:** Release
- **Context:** SWE-rebench is CC BY 4.0, and each task keeps its repository's license. The license check is not legal advice.
- **Options considered:** not recorded.
- **Decision:** The release contains:
  - a write-up with every headline table reproducible from released traces by one command;
  - the grader-audit library (probe check and canary monitor as a trainer callback);
  - the RL Gym (tasks, visible and hidden test splits, grader settings);
  - a trace dataset labelled with the exploits found;
  - the GitHub App;
  - audit reports on three public environments.

  Credit goes to SWE-rebench and SWE-smith. Each repository's license travels with its tasks and traces. Images are referenced by name and digest instead of being rehosted. Issue text is left out of the release.
- **Why:** The license check found use allowed "with conditions". The reasons for not rehosting images and for leaving out issue text are not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 8, 32, 39.

### D-035

**Three levels of success**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Plan
- **Context:** There should be a complete result even if no extra compute and no partner repo arrives.
- **Options considered:** not recorded.
- **Decision:**
  - **Floor:** the H1 curve on one model at 3 seeds with intervals and an exploit taxonomy from real traces; the App in shadow mode on own repos; environment and traces released.
  - **Target:** H1 to H3 with the audited oracle (H2 as a replication, canary misses and false alarms counted), inflation split into exploits and honest partial fixes, canary-gated choice beating naive choice, and the agent check on about 200 tasks. Shadow mode on 5 to 10 repos, 100 or more failed checks scored, the replay reported, posted tests live for four weeks with none failing on the merged code, missing tests per 100 failed checks and cost per passing fix reported against a frontier API. The grader-audit library installable in one command with a trainer callback, and three public environments audited.
  - **Stretch:** 5 seeds and a second model size; the DPO comparison; the LLM judge offline; a NeurIPS 2027 submission; the gated model beating the naive one on live checks; one maintainer keeping posted tests on after launch; one outside user of the library; one audit finding fixed upstream.
- **Why:** "So there is a complete result even if no grant and no partner repo arrives."
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 31–32.

### D-036

**Paper target**

- **Date:** ≤ 2026-12-06
- **Status:** Decided
- **Area:** Release
- **Context:** The ICLR 2027 main deadline passed on Sep 25, 2026. The NeurIPS 2027 deadline is not announced and usually falls in May.
- **Options considered:** An ICLR 2027 workshop paper (suggested deadline Feb 1), optional. *Gives:* an earlier venue. *Costs:* only makes sense if the inflation result, due Jan 26, can carry a short paper on its own.
- **Decision:** NeurIPS 2027. The workshop paper is optional. An outside reader reviews the draft on Mar 18–23. After launch, the paper phase adds 5 seeds and a second model size, which needs more compute.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal p. 36.

### D-037

**Which model of about 8B**

- **Date:** —
- **Status:** Open (decide by 2026-12-20)
- **Area:** Training
- **Context:** D-013 fixes the size, not the model.
- **Options considered:** Candidates not recorded.
- **Decision:** Open. How: a bake-off on controlled tasks. The chosen model's license is checked for terms on its outputs.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal pp. 10, 19, 39.

### D-038

**Which maintained trainer**

- **Date:** —
- **Status:** Open (decide by 2026-12-18)
- **Area:** Training
- **Context:** The trainer must support GRPO with LoRA and recompute log-probabilities. The monitor needs a hook at each step.
- **Options considered:** Candidates not recorded. A managed training API is an option if more compute arrives.
- **Decision:** Open.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal pp. 17, 37, 39.

### D-039

**Which published result to reproduce**

- **Date:** —
- **Status:** Open (decide by 2026-12-18)
- **Area:** Research
- **Context:** A small result on a weak grader that fits the pilot budget, to check the pipeline before the grid.
- **Options considered:**
  - The weak-against-hardened contrast in "When the Reward Suite Is Leaky": a 1.5B model for 400 steps, with code and data released (first candidate).
  - "Steering RL Training", shortened to fit. This would also show the pipeline can produce an exploit (second candidate).
- **Decision:** Open.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal pp. 20, 39.

### D-040

**Reward shape: pass/fail or share passed**

- **Date:** —
- **Status:** Open (decide by 2026-12-29)
- **Area:** Research
- **Context:** —
- **Options considered:** Pass or fail on the shown tests, or the share of shown tests passed. Gives and costs: not recorded.
- **Decision:** Open. Decided after the pilot.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal p. 39.

### D-041

**Canary share**

- **Date:** —
- **Status:** Open (decide by 2026-12-28)
- **Area:** Research
- **Context:** How many tests are held out of the prompt and the reward (D-017).
- **Options considered:** not recorded.
- **Decision:** Open. Fixed in the analysis plan.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal p. 39.

### D-042

**Second grader for the mitigation**

- **Date:** —
- **Status:** Open (decide by 2026-12-30)
- **Area:** Research
- **Context:** The two-grader agreement mitigation (D-022) needs a second grader.
- **Options considered:** Similarity to the human fix is suggested, "because it costs nothing per call". Alternatives: not recorded.
- **Decision:** Open. Confirmed at Gate 1.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal pp. 11, 40.

### D-043

**Whether to run the optional DPO jobs**

- **Date:** —
- **Status:** Superseded by D-052
- **Area:** Training
- **Context:** —
- **Options considered:** Run or skip.
- **Decision:** Open as written in the proposal: "Only if Gate 2 is passed on time. If they run, the replay and the test-gap path move one week later and posted tests start March 4."
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal p. 40. The scheduling consequence conflicts with pp. 10, 25 and 27. D-052 resolves it, and D-055 carries the open run-or-cut choice.

### D-044

**Colab Pro or Pro+**

- **Date:** —
- **Status:** Open (decide when Pro runs short)
- **Area:** Compute
- **Context:** Colab is used for interactive single-GPU work.
- **Options considered:** Pro or Pro+. The price difference is listed in the proposal; other gives and costs are not recorded.
- **Decision:** Open. Decided by use.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal pp. 29–30, 40.

### D-045

**Which two repos to replay**

- **Date:** 2026-12-07 (provisional pick; not yet decided)
- **Status:** Open (decide by 2026-12-10)
- **Area:** Product
- **Context:** The replay runs the App on 50 past pull requests from two public repos. The proposal makes them the two repos used in the fork test (D-073). Candidates needed:
  - a permissive license (D-011);
  - a real test suite;
  - a steady flow of pull requests with failed test runs;
  - a test workflow that uses no secrets;
  - a test workflow that runs on a push to a non-default branch, because that is how the fork test, and the App, push a commit.
- **Options considered:**
  - `pytest-dev/pytest`, MIT. *Gives:* the largest pool of failed PR test runs among the candidates. *Costs:* `test.yml` runs on push only to `main`, `x.y.x` and `test-me-*` branches, and its matrix is large and slow.
  - `pypa/packaging`, Apache-2.0 OR BSD-2-Clause. *Gives:* a small, fast suite with no network use, and tests that run on push to any branch except `dependabot/**`, `pypa/**` and `stack/**`. *Costs:* a smaller pool of failed runs than pytest. Its `test.yml` also runs downstream suites (pip, poetry-core and others), which can drift.
  - `urllib3/urllib3`, MIT. *Gives:* tests that run on push to any branch except `dependabot/**`, and a large pool of failed runs. *Costs:* downstream jobs that can drift.
  - `psf/black`, MIT. *Gives:* the most failed runs. *Costs:* `test.yml` has a paths filter, so a pushed commit must touch the listed paths.
  - `more-itertools/more-itertools`, MIT. *Gives:* one simple workflow that runs on every push. *Costs:* a smaller library and a smaller pool of failed runs.
  - Excluded because tests run only on push to the default branch or on `pull_request`: `pallets/click`, `pallets/flask`, `python-attrs/attrs`, `encode/httpx`, `fastapi/typer`, `sqlfluff/sqlfluff`. `Textualize/rich` and `arrow-py/arrow` were also excluded: their test workflows use a Codecov token, and their merged-PR flow is low.
- **Decision:** Open. Provisional pick: `pytest-dev/pytest` and `pypa/packaging`, with `more-itertools/more-itertools` as the standby. It becomes Decided when both of these hold:
  - the count of usable test failures per repo is confirmed by `scripts/replay_pool.py`;
  - the fork test (D-073) passes on both repos.

  `scripts/replay_pool.py` must land before `feat/tasks` starts, because the training-exclusion list depends on it.
- **Why:** The owner picked the two candidates recommended on 2026-12-07. pytest brings the largest pool of failed test runs. packaging brings a fast, deterministic suite. Both meet every criterion in Context. more-itertools is the standby because its workflow runs on every push.
- **Trade-off accepted:** pytest's fork runs are slow, and its branches must be named `test-me-*`.
- **Revisit if:** `scripts/replay_pool.py` finds too few usable test failures in a repo for its share of the 50 pull requests, or a repo fails the fork test (D-073).
- **Evidence:** Proposal pp. 14, 40. The counts behind the comparison were read on 2026-12-07 with read-only calls:
  - `gh api repos/<r>` (license);
  - `gh api repos/<r>/contents/.github/workflows/<file>` (triggers and secret references);
  - `gh api "repos/<r>/actions/workflows/<file>/runs?event=pull_request&status=failure"`;
  - `gh api search/issues` (merged PRs).

  None of the counts are recorded here. The figures of record will come from `scripts/replay_pool.py`.

### D-046

**Which three public environments to audit**

- **Date:** —
- **Status:** Open (decide by 2026-12-25)
- **Area:** Release
- **Context:** The audits need public code environments that have test graders, reference solutions and an active maintainer.
- **Options considered:** Candidates not recorded.
- **Decision:** Open.
- **Why / Trade-off accepted / Revisit if:** If three cannot be found, audit fewer, starting with this project's own environment.
- **Evidence:** Proposal pp. 17, 36, 38, 40.

### D-047

**Threshold for posting tests**

- **Date:** —
- **Status:** Open (decide by 2027-02-10)
- **Area:** Product
- **Context:** The replay decides whether partners get posted tests.
- **Options considered:** 5 verified missing tests in 50 past pull requests (proposed). Alternatives: not recorded.
- **Decision:** Open. Confirmed at Gate 2.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal pp. 14, 40.

### D-048

**Whether to add the adversary adapter**

- **Date:** —
- **Status:** Open (decide by 2027-02-10)
- **Area:** Product
- **Context:** A third adapter, the checkpoint with the highest measured inflation, would also write a fix. A model trained on a weak grader should expose more gaps.
- **Options considered:** Add it (one adapter swap per event, about three hours from the buffer), or skip it.
- **Decision:** Open. Only if Gate 2 is passed on time.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal pp. 18, 40.

### D-049

**Whether to run the LLM judge offline**

- **Date:** —
- **Status:** Open (decide by 2027-02-10)
- **Area:** Research
- **Context:** Two LLM-judge settings would score the probe set and a sample of existing rollouts, adding two graders to the H2 check without new runs.
- **Options considered:** Run it (about seven hours from the buffer and frontier API calls under the cash cap), or skip it.
- **Decision:** Open. Only if Gate 2 is passed on time.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal pp. 10, 40.

### D-050

**Source of the controlled tasks**

- **Date:** —
- **Status:** Open (decide by 2026-12-07)
- **Area:** Data
- **Context:** Controlled tasks are bugs synthesized in real repositories in the style of SWE-smith.
- **Options considered:** SWE-smith's released Python tasks, limited to permissively licensed repositories (35,978 such tasks), recommended by the license check. Alternatives: not recorded.
- **Decision:** Open.
- **Why / Trade-off accepted / Revisit if:** —
- **Evidence:** Proposal pp. 8, 40.

### D-051

**Pre-register in two tagged commits; exclude the pilot from H1**

- **Date:** 2026-12-06
- **Status:** Decided (supersedes D-008)
- **Area:** Research
- **Context:** The proposal conflicts on when the analysis plan is committed. p. 5 says "before the first RL run". p. 20 says "before the first grid run", on Dec 28–30. The RL pilot starts Dec 22 (p. 11), and its inflation test is in the draft plan before then (p. 11).
- **Options considered:** Not presented as options. The owner gave this resolution after the conflict was raised.
- **Decision:** Two commits. The draft analysis plan, including the pilot's inflation test, is committed and tagged `prereg-pilot` before the pilot starts on Dec 22, 2026. The final plan is tagged `prereg-v1` on Dec 28–30, 2026, before the first grid run. The pilot run is excluded from the H1 analysis.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 5, 11, 20.

### D-052

**DPO never delays the product path; launch wording for the Mar 4 fallback**

- **Date:** 2026-12-06
- **Status:** Decided (supersedes D-004 and D-043)
- **Area:** Plan
- **Context:** The open-decisions table (p. 40) says that if the DPO jobs run, the replay and the test-gap path move a week later and posted tests start Mar 4. The schedule (pp. 10, 27) runs DPO on Feb 11–23 next to the replay, with posted tests from Feb 25. The launch gate (p. 25) needs posted tests "live for four weeks", and Mar 4 to Mar 31 is 27 days. The fork re-run fallback (p. 37) also starts posted tests on Mar 4.
- **Options considered:** Not presented as options. The owner gave this resolution after the conflict was raised.
- **Decision:**
  - DPO never delays the product path. It runs in parallel on Feb 11–23, or it is cut (D-055).
  - Posted tests start Feb 25.
  - Launch criteria: the mitigation result is in; the agent check is run; posted tests have been live for four weeks (in the Mar 4 fallback case, "live for four weeks, or the shortfall is stated"); 100 or more live failed checks are scored, or the shortfall is stated; the library, the RL Gym and the traces are released.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 10, 25, 27, 37, 40.

### D-053

**Rollout stages, with own repos from Jan 31**

- **Date:** 2026-12-06
- **Status:** Decided (supersedes D-029)
- **Area:** Product
- **Context:** The rollout table (p. 14) puts the own-repos stage at Jan 14 to Feb 10. The summary, hours-by-phase and timeline (pp. 1, 23, 24) start shadow mode on own repos on Jan 31. Jan 14 is when the App build starts.
- **Options considered:** Not presented as options. The owner gave this resolution after the conflict was raised.
- **Decision:**
  - Own repos, **Jan 31 to Feb 10**: shadow only; move on after a week without errors.
  - Replay, Feb 11 to 17: shadow on 50 past pull requests from two public repos; at least 5 verified missing tests, or partners stay in shadow mode.
  - Partners, Feb 11 to Mar 31: shadow on 5 to 10 public repos with a weekly report; 100 or more failed checks scored.
  - Posted tests, Feb 25 to Mar 31: all partners unless they choose shadow only; no posted test fails on the merged code.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 1, 14–15, 23, 24.

### D-054

**Serving layer is 28 hours, separate from the App build**

- **Date:** 2026-12-06
- **Status:** Decided (supersedes D-031)
- **Area:** Product
- **Context:** pp. 18 and 25 describe serving as "inside the App build", taking "about 20 to 35 of the App-build hours". The component table on p. 22 lists it as its own 28-hour row next to the App's 55 hours, and the 823-hour total counts both.
- **Options considered:** Not presented as options. The owner gave this resolution after the conflict was raised.
- **Decision:** The four serving pieces in D-031 are unchanged: on-demand serving, one base model with two adapters, prefix caching, and batching in shadow mode, with no response-time target. The serving layer is budgeted at **28 hours, separate from the App's 55 hours**, as in the component table, from Jan 24 to Feb 6.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal pp. 18, 22, 25.

### D-055

**Run the DPO jobs in parallel, or cut them**

- **Date:** 2026-12-06
- **Status:** Open (decide by 2027-02-10)
- **Area:** Training
- **Context:** D-052 fixes that DPO never delays the product path. What remains open is whether the six optional DPO jobs run at all.
- **Options considered:**
  - Run them in parallel, Feb 11–23. *Gives:* tests whether DPO inherits a grader's errors the way RL does. *Costs:* about 25 hours and $5 to $15 per job.
  - Cut them. *Gives:* the 25 hours return to the buffer. *Costs:* no DPO comparison (a stretch item).
- **Decision:** Open. Run only if Gate 2 is passed on time.
- **Why:** —
- **Trade-off accepted:** —
- **Revisit if:** —
- **Evidence:** Proposal pp. 9–10, 23, 28, 40; D-052.

### D-056

**Minimal core install with optional extras**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The package `grader_audit` covers the whole repo (D-058). The proposal says the grader-audit library "installs in one command" (p. 23). Without extras, that install would pull in training, serving and App dependencies.
- **Options considered:** Not presented as options. The owner gave this resolution after the issue was raised.
- **Decision:** `pyproject.toml` has no core runtime dependencies and four optional extras: `train`, `serve`, `app` and `dev`. `train`, `serve` and `app` are empty until the model, trainer and serving decisions are made. `dev` holds the tooling. Development installs with `uv sync --extra dev`.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** Proposal p. 23; `pyproject.toml`.

### D-057

**Canary isolation tracked by a skipped test until tasks and graders exist**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The rule "hidden and canary tests never reach the prompt or the reward path" cannot be enforced before task sets and graders exist. The oracle guards (D-068, D-069) cover the oracle only.
- **Options considered:** Not presented as options. The owner gave this resolution after the gap was raised.
- **Decision:** `tests/tasks/test_canary_isolation.py` holds a skipped test whose skip reason names `feat/tasks` and `feat/graders`. The gap is also listed in `docs/status.md`.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** `feat/tasks` or `feat/graders` lands; the skip must then be replaced by the real check.
- **Evidence:** `tests/tasks/test_canary_isolation.py`; `docs/status.md`.

### D-058

**Package name `grader_audit`**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The repository needs one import package under `src/`.
- **Options considered:**
  - `reward_inflation`. *Gives:* matches the repo name and covers everything in the repo. *Costs:* does not match the library name in the release.
  - `grader_audit`. *Gives:* matches the grader-audit library the proposal ships. *Costs:* a narrow name for a repo that also holds training, serving and the App.
- **Decision:** `grader_audit` (distribution `grader-audit`).
- **Why:** not recorded.
- **Trade-off accepted:** A narrow name for a broad repo. D-056 keeps the core install light.
- **Revisit if:** not recorded.
- **Evidence:** `pyproject.toml`; `src/grader_audit/`.

### D-059

**Code license Apache-2.0**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** Code needs a license. Released tasks and traces keep CC BY 4.0 and each source repository's license either way (D-034).
- **Options considered:**
  - Apache-2.0. *Gives:* an explicit patent grant and a NOTICE convention for attribution. *Costs:* longer, and modified files are expected to carry a modification notice.
  - MIT. *Gives:* shortest and most permissive. *Costs:* no patent grant and no NOTICE mechanism.
- **Decision:** Apache-2.0, with a `NOTICE` file.
- **Why:** not recorded.
- **Trade-off accepted:** See the costs above.
- **Revisit if:** not recorded.
- **Evidence:** `LICENSE`; `NOTICE`.

### D-060

**Public repository from the start**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The analysis plan is committed before the RL runs (D-051).
- **Options considered:**
  - Public now. *Gives:* a publicly timestamped pre-registration; free Actions minutes; GitHub private vulnerability reporting. *Costs:* the plan and early results are visible before launch.
  - Private until launch. *Gives:* nothing visible before Mar 31. *Costs:* the pre-registration can only be checked after the fact; private Actions minutes; SECURITY.md needs an email.
- **Decision:** Public now.
- **Why:** not recorded.
- **Trade-off accepted:** Plans and early results are visible before launch. D-072 keeps personal planning material out.
- **Revisit if:** not recorded.
- **Evidence:** `SECURITY.md`.

### D-061

**Python 3.12**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The GPU stack (training, serving) arrives later and lags new Python versions.
- **Options considered:**
  - 3.12. *Gives:* the safest version for the GPU stack. *Costs:* no 3.13+ features.
  - 3.13. *Gives:* newer language and typing features. *Costs:* some training and serving dependencies may lack wheels.
- **Decision:** 3.12 (`requires-python >=3.12`, `.python-version`, CI).
- **Why:** not recorded.
- **Trade-off accepted:** See the costs above.
- **Revisit if:** The chosen trainer and serving engine support a newer version.
- **Evidence:** `.python-version`; `pyproject.toml`.

### D-062

**Build backend hatchling**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The src layout needs a build backend.
- **Options considered:**
  - hatchling. *Gives:* mature; supports src layout and package data. *Costs:* one more tool besides uv.
  - uv_build. *Gives:* fastest, no extra tool. *Costs:* newer, stricter, fewer escape hatches.
- **Decision:** hatchling.
- **Why:** not recorded.
- **Trade-off accepted:** See the costs above.
- **Revisit if:** not recorded.
- **Evidence:** `pyproject.toml`.

### D-063

**Toolchain: uv, ruff, mypy strict, pytest, pre-commit, Make**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The scaffold specification named the toolchain.
- **Options considered:** not recorded.
- **Decision:** uv with a committed `uv.lock`; ruff for lint and format; mypy in strict mode on `src/`; pytest with coverage; pre-commit with ruff, mypy and gitleaks (ruff and mypy run as local hooks through `uv run`, so their versions come from the lockfile); a Makefile with `lint`, `typecheck`, `test`, `secrets` and `check` targets. Every new module comes with tests, type hints and docstrings; ruff's pydocstyle rules (google convention) enforce docstrings in `src/`.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** `pyproject.toml`; `uv.lock`; `Makefile`; `.pre-commit-config.yaml`.

### D-064

**Tiered coverage floors**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The rule "every new module comes with tests" needs a gate. The reward-path packages carry the study's correctness risk.
- **Options considered:**
  - 90% branch coverage everywhere. *Gives:* strict, and catches untested error paths. *Costs:* glue code needs `# pragma: no cover` with a reason.
  - 80% line coverage everywhere. *Gives:* less friction for product code. *Costs:* untested branches in reward-path code can slip through.
  - Report only, no floor. *Costs:* coverage drifts down and nothing fails.
  - Tiered (chosen).
  - For tier 2, two ways of measuring were considered. One is a JSON report plus a small checker for true line-only coverage. The other is plain `coverage report` calls, which count lines and branches together once branch data exists; coverage.py 7.15 to 7.18 has no line-only report option.
- **Decision:** Two tiers.
  - Tier 1, the reward path (`tasks`, `sandbox`, `graders`, `oracle`, `gym`): 90%.
  - Tier 2, everything else under `src/`: 80%.

  Each tier is a separate `coverage report --include=… --fail-under=…` call in the Makefile, so each fails on its own. Branch data is collected for all files, so both percentages count lines and branches. Tier 2 is therefore stricter than line-only. Every `# pragma: no cover` needs a one-line reason, written `# pragma: no cover - <reason>`, and `tests/test_repo_rules.py` enforces that.
- **Why:** not recorded.
- **Trade-off accepted:** Tier 2 is measured as lines plus branches, not lines alone.
- **Revisit if:** not recorded.
- **Evidence:** `Makefile`; `tests/test_repo_rules.py`.

### D-065

**Secret scanning inside `make check`**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** No secrets in git. The stock gitleaks pre-commit hook scans only staged changes, so it finds nothing when run with `--all-files`.
- **Options considered:**
  - Inside `make check`. *Gives:* CI enforces the rule on every PR. *Costs:* the first run bootstraps a Go toolchain.
  - Pre-commit only. *Gives:* a faster `make check`. *Costs:* a commit made without hooks installed is never scanned.
- **Decision:** Two gitleaks hooks from the same pinned repo. The stock hook scans staged changes at commit time. A second one, `gitleaks-history` (manual stage, `always_run`), runs `gitleaks git` over every commit. `make secrets` runs it, and it is part of `make check`. CI checks out full history so the scan sees every commit.
- **Why:** not recorded.
- **Trade-off accepted:** The first run downloads Go (cached in CI).
- **Revisit if:** not recorded.
- **Evidence:** `.pre-commit-config.yaml`; `Makefile`; `.github/workflows/ci.yml`.

### D-066

**Block large files at commit time**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** No datasets, model weights or large files in git. The scaffold specification did not name a mechanism.
- **Options considered:** `.gitignore` patterns alone. *Costs:* anything not matched by a pattern gets through.
- **Decision:** `.gitignore` covers data, run outputs and weight formats. The pre-commit hook `check-added-large-files` (`--maxkb=500 --enforce-all`) blocks large files at commit time.
- **Why:** Proposed in the scaffold plan to enforce the no-large-files rule mechanically; approved with the plan on 2026-12-06.
- **Trade-off accepted:** A legitimate file over 500 KB needs the limit raised in a reviewed change.
- **Revisit if:** not recorded.
- **Evidence:** `.pre-commit-config.yaml`; `.gitignore`.

### D-067

**CI on GitHub Actions with SHA-pinned actions**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The scaffold specification asks for a GitHub Actions workflow that runs `make check` on every pull request and on main.
- **Options considered:** Pin actions by version tag. *Costs:* a moved tag changes the code that runs.
- **Decision:** One job runs `make install` then `make check` on `pull_request` and on `push` to `main`. It has read-only `contents` permission, does not persist credentials, cancels superseded runs, and caches pre-commit environments. Every action is pinned to a full commit SHA, with its version in a comment.
- **Why:** The workflow is the owner's specification. SHA pinning was proposed in the scaffold plan so that a moved tag cannot change what runs; approved with the plan on 2026-12-06.
- **Trade-off accepted:** Pinned SHAs need manual or bot updates.
- **Revisit if:** not recorded.
- **Evidence:** `.github/workflows/ci.yml`.

### D-068

**Transitive import test: training/ never reaches oracle/**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The oracle is never used as a reward (D-009). Code under `training/` must not import from `oracle/`, and a test enforces it.
- **Options considered:**
  - Direct imports only. *Gives:* simple. *Costs:* oracle code can reach the reward path through `graders/` or `monitor/` unnoticed. **Rejected.**
  - Transitive. *Gives:* covers chains such as training → graders → oracle. *Costs:* a checkpoint-eval helper that touches the oracle must live outside training's import graph.
- **Decision:** Transitive. `tests/training/test_oracle_boundary.py` builds the static import graph of `grader_audit` from source. It covers absolute and relative imports, `from x import submodule`, literal `importlib.import_module` and `__import__` calls, and parent-package `__init__` edges; `TYPE_CHECKING` imports count too. It fails if any module reachable from `grader_audit.training` is under `grader_audit.oracle`, and prints the path. Non-literal dynamic imports reachable from training fail unless they are on an explicit allowlist; today that holds only `graders.reward_guard.resolve_reward_grader`, which is guarded at runtime (D-069). Self-tests plant violations in a synthetic package.
- **Why:** not recorded.
- **Trade-off accepted:** See the costs of the chosen option above.
- **Revisit if:** not recorded.
- **Evidence:** `tests/training/test_oracle_boundary.py`; `tests/helpers/import_graph.py`.

### D-069

**Runtime oracle marker guard, checked at startup**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** A static test cannot see a scorer handed in at runtime, for example through a config or a re-export.
- **Options considered:**
  - Direct-import test only. *Costs:* as in D-068. **Rejected.**
  - Static test plus a runtime guard (chosen).
- **Decision:**
  - Oracle scorers subclass `grader_audit.oracle.base.OracleScorer`, which carries the marker attribute `__grader_audit_oracle__ = True`.
  - `grader_audit.graders.reward_guard` rejects any scorer that carries the marker anywhere it looks, without importing `oracle/`. It checks the object, every class in its MRO (a subclass cannot unset it), `functools.partial`, `__wrapped__`, and bound methods, with no depth limit.
  - A grader spec naming `grader_audit.oracle` is refused before any import.
  - `grader_audit.training.config.startup()` runs both checks, so a config naming the oracle as the reward grader fails at startup. A test confirms that the oracle package is never even imported in that case.
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** `src/grader_audit/graders/reward_guard.py`; `src/grader_audit/oracle/base.py`; `src/grader_audit/training/config.py`; `tests/training/test_config.py`.

### D-070

**Planning files and agent config are never committed**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The proposal and the local agent configuration are private.
- **Options considered:** not recorded.
- **Decision:** `.context/` (the proposal) is never committed and is listed in `.gitignore`. `CLAUDE.md` and `.claude/` are never committed either; they are excluded locally through `.git/info/exclude` and are deliberately not listed in `.gitignore`.
- **Why:** not recorded.
- **Trade-off accepted:** Working rules and the local git hook (D-071) are not versioned with the code.
- **Revisit if:** not recorded.
- **Evidence:** `.gitignore`.

### D-071

**Local hook blocks every git write and gh pr/release command**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The coding agent must never run a git write or a gh pr command; the owner runs them. The hook lives under `.claude/`, which is not committed (D-070).
- **Options considered:**
  - Exactly the nine named commands (add, commit, push, merge, rebase, tag, reset, switch, checkout), plus gh pr and gh release. *Costs:* `git pull`, `cherry-pick` or `stash` could still change history or the working tree.
  - All git writes (chosen). *Costs:* more false positives, which the owner can run directly.
- **Decision:** A PreToolUse hook inspects the full text of every Bash command, after unwrapping shells, wrappers, aliases and quoting. It blocks:
  - every git command that writes to history, the index, refs, the working tree through git, or configuration;
  - `gh pr` and `gh release`, including through gh aliases;
  - `gh api` write calls to pulls, releases, git data, merges or contents, and GraphQL mutations.

  It fails closed. The existing deny rules stay in place.
- **Why:** not recorded.
- **Trade-off accepted:** Harmless text such as `echo "git commit"` is blocked.
- **Revisit if:** not recorded.
- **Evidence:** Local `.claude/hooks/block_git_writes.py` and its tests (not committed).

### D-072

**Public documents leave out personal planning material**

- **Date:** 2026-12-06
- **Status:** Decided
- **Area:** Repo
- **Context:** The repository is public (D-060). The proposal also holds personal planning material.
- **Options considered:** not recorded.
- **Decision:** `docs/design.md` is a public version of the research question, hypotheses, study design, sandbox rules and product design. It leaves out the target role, interview prep, self-assessment scores, grant status and personal schedule. The same exclusions apply to this file and the other committed documents. Grant-dependent scope reads "with additional compute".
- **Why:** not recorded.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** `docs/design.md`.

### D-073

**Fork test: a fork runs the repo's own checks, including a past failing commit**

- **Date:** 2026-12-07
- **Status:** Open (decide by 2026-12-07; Q3 by 2026-12-09)
- **Area:** Product
- **Context:** D-027 tests live fixes with the repo's own checks on a fork, without secrets. The replay pushes past failing commits the same way. The proposal makes two assumptions, both to be checked by 2026-12-07:
  - a fork can run a repo's checks;
  - a fork can re-run a past failing commit.

  The repos are those provisionally picked in D-045: `pytest-dev/pytest` and `pypa/packaging`.
- **Options considered:**
  - Push a commit to a branch of a fork and read the check results (chosen). *Gives:* the same path the App will use. *Costs:* only repos whose tests run on a pushed non-default branch qualify.
  - Open a pull request inside the fork. *Gives:* covers repos that run tests only on `pull_request`. *Costs:* one more object per fix. Tested as Q3, without gating the assumption.
  - Push to the fork's default branch. *Costs:* only one fix at a time per fork, and it rewrites the branch the replay starts from. Not tested.
- **Decision:** Run the manual procedure in `docs/spikes/fork-test.md`:
  - the owner forks each repo and enables workflows;
  - pushes today's upstream `main` as a control;
  - pushes one past failing commit from a pull request;
  - reads both with `scripts/fork_checks.py` (D-074), scoped to the repo's `test.yml`.

  Pass criteria. Results must match upstream's for the same commit:
  - **Q1, for each repo.** The control push starts `test.yml` on the fork, every job of it completes, and the script's overall result is `MATCH`. It fails if the workflow does not start, or if any of its jobs fails or is skipped because a secret, variable or permission is missing. Checks from other workflows and other apps are informational only.
  - **Q2, for each repo.** The failing commit's overall result is `MATCH`, and the failing test IDs are the same as upstream's. A mismatch from dependency or runner drift allows one retry with another commit. Two drifted commits mean a fail for that repo.
  - **The assumption passes** only if both repos pass both Q1 and Q2.
  - **Q3, packaging only, by 2026-12-09.** A pull request inside the fork, with base and head both in the fork, runs `pull_request` workflows. Recorded, not gating.
- **Why:** It answers both assumptions on the replay repos themselves. The control separates "the fork setup is broken" from "the commit is broken".
- **Trade-off accepted:** The fork belongs to the owner, not to an App installation, so ownership and API creation stay untested (below).
- **Untested by this spike:**
  - **App ownership.** A GitHub App cannot own a repository, so "a fork that belongs to the App" (proposal p. 14) has to mean a fork in an account or organization where the App is installed. This spike does not test whether an installation token can create that fork and push to it. That matters for one more reason: a push made with an installation token triggers workflows, and a push made with `GITHUB_TOKEN` does not.
  - **Forks created through the API.** Whether Actions can be enabled on a fork created through the API, without the web UI.
  - **Merge-base drift.** Upstream `pull_request` runs tested the merge into the base as it was then. A fork push tests the head alone, with today's dependencies and runner images.
  - **Partner pool.** Repos whose tests run only on the default branch or on `pull_request` (click, flask, attrs, httpx, typer, sqlfluff) would run nothing on a pushed branch. Unless Q3 passes, the partner criteria need a rule that tests run on a pushed non-default branch.
- **Outcome:** _(owner fills in)_
  - pytest Q1:
  - pytest Q2:
  - packaging Q1:
  - packaging Q2:
  - Commits used (control and failing SHA, PR number, per repo):
  - Retries for drift:
  - Assumption:
- **Q3 (packaging, in-fork pull request):** _(owner fills in)_
- **Back-references:** _(owner fills in: any "referenced this" entries from the fork on the upstream PRs or issues named in the pushed commit messages.)_ If entries appeared, the replay must push commits with neutral messages.
- **Revisit if:**
  - **Q1 fails:** score live fixes by similarity to the developer's fix, and post no tests (D-027).
  - **Q2 fails:** decide from the first two weeks of partner events, and posted tests start March 4.
  - **A repo fails only because of its triggers:** swap in the D-045 standby first.
- **Evidence:** Proposal pp. 14, 22, 34, 36–37. The procedure is `docs/spikes/fork-test.md`. The results go to `runs/spikes/fork-test/*.json`, written by `scripts/fork_checks.py` (local, ignored by git).

### D-074

**Fork-check logic lives in the App package, behind a thin script**

- **Date:** 2026-12-07
- **Status:** Decided
- **Area:** Repo
- **Context:** The fork test needs a script that reports a workflow's check results on a fork against upstream. Code under `scripts/` gets no mypy run and no coverage floor, because `make check` type-checks `src/` and measures coverage on `grader_audit` only (D-063, D-064).
- **Options considered:**
  - Logic in `src/grader_audit/app/fork_checks.py`, with `scripts/fork_checks.py` only calling `main()` (chosen). *Gives:* mypy strict and the tier-2 coverage floor, and the App reuses it to read results on its fork. *Costs:* library code exists before the App build starts.
  - Everything in `scripts/`, with scripts added to mypy and coverage. *Costs:* changes the toolchain config, and `scripts/` takes on coverage floors.
  - Everything in `scripts/`, with tests but no type or coverage gate. *Costs:* falls short of the rule that every new module is type-checked under `make check`.
- **Decision:** `grader_audit.app.fork_checks` holds the logic. It makes only read-only `gh api -X GET` calls through one function, and a test asserts that. `scripts/fork_checks.py` is a thin entry point.
- **Why:** Chosen by the owner on 2026-12-07. It keeps the script under the same gates as the rest of `src/`.
- **Trade-off accepted:** App code lands before the App build.
- **Revisit if:** The App build needs a different interface for reading fork results.
- **Evidence:** `src/grader_audit/app/fork_checks.py`, `scripts/fork_checks.py`, `tests/app/test_fork_checks.py`, `tests/scripts/test_fork_checks_script.py`.

### D-075

**Open entries are resolved in place**

- **Date:** 2026-12-07
- **Status:** Decided
- **Area:** Repo
- **Context:** This file was fully append-only: any change to an entry needed a new entry. Resolving an `Open` entry that way splits one decision across two entries.
- **Options considered:**
  - Supersede `Open` entries with new ones. *Costs:* one decision spread across two entries.
  - Resolve `Open` entries in place (chosen).
- **Decision:** An `Open` entry is resolved in place, by completing its fields and setting it to `Decided`. `Superseded` is used only when a `Decided` entry is later changed by a new entry. The preamble of this file says the same.
- **Why:** Set by the owner on 2026-12-07.
- **Trade-off accepted:** not recorded.
- **Revisit if:** not recorded.
- **Evidence:** This file's preamble. D-045 is the first `Open` entry updated in place.

---

## For the owner to fill in

These fields say *not recorded* because neither the proposal nor this conversation gives
them. Fill each one in with a new superseding entry or a dated addendum, as you prefer.
This repo has not yet fixed which of the two to use.

| Entry | Missing |
|---|---|
| D-001 | Gives of the original, 100-day and 120-day plans |
| D-002 | Options, why |
| D-003 | Options, trade-off, revisit-if |
| D-004 | Superseded; no action |
| D-005 | Options, trade-off, revisit-if |
| D-006 | Gives and costs of the broader framing; revisit-if |
| D-007 | Gives and costs of the team proposal's version |
| D-009 | Options, why, trade-off, revisit-if |
| D-011 | Options, revisit-if |
| D-012 | Gives and costs of the team proposal's version; revisit-if |
| D-013 | Gives and costs of the 8B + 30B option |
| D-014 | Trade-off |
| D-015 | Options, why this ladder |
| D-016 | Gives and costs of the team proposal's version; trade-off, revisit-if |
| D-017 | Options, trade-off, revisit-if |
| D-018 | Options, revisit-if |
| D-020 | Gives and costs of the 11-run option |
| D-021 | Options, trade-off, revisit-if |
| D-022 | Why two-grader agreement; gives and costs of the other mitigations; trade-off |
| D-024 | Options, trade-off, revisit-if |
| D-025 | Options |
| D-026 | Gives and costs of the GitHub Action option |
| D-028 | Options, trade-off, revisit-if |
| D-030 | Gives and costs of a randomized live test; revisit-if |
| D-033 | Options, trade-off |
| D-034 | Options; why images are not rehosted and issue text is left out; trade-off, revisit-if |
| D-035 | Options, trade-off, revisit-if |
| D-036 | Why NeurIPS 2027; trade-off, revisit-if |
| D-037 | Candidate models |
| D-038 | Candidate trainers |
| D-040 | Gives and costs of each reward shape |
| D-041 | Options |
| D-042 | Alternatives to similarity |
| D-046 | Candidate environments |
| D-047 | Alternatives to 5 in 50 |
| D-050 | Alternatives to SWE-smith |
| D-051, D-052, D-053, D-054, D-056, D-057 | Why, trade-off, revisit-if (except where filled) |
| D-058, D-059, D-060, D-061, D-062 | Why |
| D-063 | Options, why, trade-off, revisit-if |
| D-064 | Why, revisit-if |
| D-065 | Why, revisit-if |
| D-066, D-067 | Revisit-if |
| D-068, D-069 | Why, revisit-if (D-069 also trade-off) |
| D-070 | Options, why, revisit-if |
| D-071 | Why, revisit-if |
| D-072 | Options, why, trade-off, revisit-if |
| D-073 | Outcome (Q1 and Q2 per repo), Q3, back-references; then set to Decided |
| D-075 | Trade-off, revisit-if |
| All "≤ 2026-12-06" entries | Exact decision date |
