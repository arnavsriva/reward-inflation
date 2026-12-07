# configs

Configuration files, in TOML. Training configs are read by
`grader_audit.training.config`. At startup it refuses any config whose reward grader
is an oracle scorer ([D-069](../DECISIONS.md#d-069)). A minimal training config looks
like this:

```toml
[reward]
grader = "grader_audit.graders.<module>:<Grader>"
```

Configs hold settings, never secrets. Credentials come from the environment (see
`.env.example`).
