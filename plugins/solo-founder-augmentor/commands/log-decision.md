---
description: Record a decision journal entry (options, assumptions, probabilities, pre-mortem, kill criteria, review date)
argument-hint: "[the decision you're facing]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

I'm deciding: $ARGUMENTS

Use the decision-journal skill. Walk me through the entry one section at a time, challenge weak spots (fewer than 3 options, no kill criteria, overconfident probabilities), then format the entry and ask before appending it to `decision-journal.md` in the current directory. If that file has entries whose review date has passed, list them at the end.
