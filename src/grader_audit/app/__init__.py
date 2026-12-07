"""The GitHub App: shadow mode first, then posted missing tests.

In shadow mode the App watches for failed checks, has three models write a
fix, tests each fix with the repo's own checks on a fork that belongs to the
App and has none of the repo's secrets, and scores it against what the
developer merged. Nothing is posted.

From the posted-tests stage on, it posts one comment per merged pull request
at most: a test the repo's checks were missing. A test is posted only if it
passes on the merged code three times in a row, fails on the alternative fix,
changes test files only, and the pull request has no earlier comment from the
App. A kill switch stops all posting.
"""
