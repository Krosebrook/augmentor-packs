---
description: "Draft a calm, specific message to a teacher, counselor, or school office"
argument-hint: "[recipient role, issue, facts/dates, what you want]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Draft a school message: $ARGUMENTS

Follow the school-communication skill. Use only the facts I gave; mark anything to fill in `[CONFIRM]`. Give a warm version and a more formal version, one topic, with a clear request. Drafts only — I'll send. Flag anything that might need an advocate or professional.

Before you hand over the message, have the `message-tone-checker` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
