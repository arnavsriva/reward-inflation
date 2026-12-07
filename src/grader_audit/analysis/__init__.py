"""Analysis of logged outputs: inflation, overstatement and the hypotheses.

Inflation is the gain the grader reports minus the gain the oracle reports,
for the same model and tasks. Overstatement is the grader's score minus the
oracle's score at one checkpoint. This package tests H1 to H5 as the committed
analysis plan states, splits inflation into exploits and honest partial
fixes, and regenerates every headline table from logged outputs. No number in
a document is typed by hand.
"""
