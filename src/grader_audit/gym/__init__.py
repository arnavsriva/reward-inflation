"""The RL Gym: tasks, sandbox and graders assembled into one environment.

An episode gives the model the failing tests and the relevant files, accepts
a patch in at most three turns, runs it in the sandbox, and returns the
reward computed by the configured grader. The gym is on the reward path, so
it never reads hidden or canary tests and never imports the oracle.
"""
