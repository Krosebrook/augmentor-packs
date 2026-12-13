---
description: Run your weekly CEO review — scoreboard, commitments, the one constraint, next week's top 3
argument-hint: "[optional: paste this week's metrics/notes]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Run my weekly CEO review. Notes/metrics so far: $ARGUMENTS

Follow the weekly-ceo-review skill. Ask me one agenda block at a time and wait for my answers. If a `ceo-review-log.md` exists in the current directory, read the last entry first to check last week's commitments. At the end, produce the log entry and ask before appending it to `ceo-review-log.md`.
