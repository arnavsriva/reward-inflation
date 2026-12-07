"""On-demand serving of tuned models for the GitHub App.

Four required pieces: start the model when failed checks arrive and shut it
down after; keep one base model loaded and swap the naive and canary-gated
LoRA adapters per request; reuse the shared prompt with prefix caching; and
batch the day's events into one GPU session. There is no response-time
target, because tests are posted after the merge in the daily batch.
"""
