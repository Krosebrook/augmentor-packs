---
name: failing-test-triage
description: "Use when a test suite has failures and the user wants to understand and fix them efficiently. Groups failures by shared root cause, orders them by dependency, and fixes or proposes fixes one group at a time, deciding whether the test or the code is wrong. Never deletes or weakens tests to go green."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Failing Test Triage

1. **Run and capture:** full output with the exact command. Note environment (versions, OS, CI vs. local).
2. **Group:** cluster failures by error type and shared frame (same import error, same fixture, same assertion helper). One root cause often explains many failures.
3. **Order:** fix infrastructure groups (imports, fixtures, config) before logic groups.
4. **Decide per group: test wrong or code wrong?** Check the intent in requirements, commit history, and naming. If unclear, ask `[CONFIRM: intended behavior]`.
5. **Fix one group, re-run, repeat.** Show what changed and why.
6. **Flaky tests:** look for time, order, randomness, shared state, network. Quarantine only with an issue reference and an owner.

## Rules
- Never delete, skip, or loosen assertions just to pass. If a test is obsolete, say why and let the user decide.
- Report remaining failures honestly.
