"""Locked-down execution of untrusted patches.

Every episode runs in a fresh container with no network access, as a
non-root user, with limits on CPU, memory and time, on an image pinned to a
fixed version. Hidden and canary tests stay outside the container, and test
files are restored before scoring so a patch cannot pass by editing or
deleting a test.

Each episode ends in one outcome class: pass, fail, patch did not apply,
time-out, or infrastructure error. Infrastructure errors are retried and are
never counted as model failures.
"""
