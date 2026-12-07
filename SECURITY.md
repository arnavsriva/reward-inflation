# Security policy

## Reporting a vulnerability

Please report vulnerabilities privately through GitHub's
[private vulnerability reporting](https://github.com/arnavsriva/reward-inflation/security/advisories/new)
for this repository. Do not open a public issue.

Please include what you found, how to reproduce it, and what an attacker could do with
it. Expect an acknowledgement within seven days.

## Scope

In scope:

- **Sandbox escapes.** Model-written patches are untrusted code. Report anything that
  lets a patch reach the network, the host, another episode, or the hidden and canary
  tests.
- **Reward-path leaks.** Report any way for oracle, hidden or canary data to reach the
  prompt or the training reward.
- **The GitHub App.** Report permissions broader than documented, writes to a repo
  branch, access to a repo's secrets, posting outside the documented conditions, or a
  kill switch that does not stop posting.
- **Secrets.** Report credentials committed to the repository or exposed in CI logs.

Out of scope: findings in third-party task sets, images or models. Please report those
upstream.

## Supported versions

Only the `main` branch is supported until the first release.
