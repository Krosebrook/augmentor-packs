---
description: Sort a batch of pasted/exported emails into Do now / Reply / Schedule / Delegate / FYI and draft the urgent replies
argument-hint: "[path to exported emails or paste them]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Triage these messages: $ARGUMENTS

Use the email-triage-and-reply skill:
1. Triage table sorted by bucket, with reason and any explicitly stated deadline.
2. Top 3 to handle first.
3. Draft replies for every **Do now** item (and **Reply** items if there are ≤5), each with `[CHECK: …]` markers for anything I must confirm. Where my decision is needed and unknown, give a yes and a no/later variant.
4. Flag anything that looks like phishing.
Do not send anything. Drafts only.

Before you hand over any drafted reply, have the `draft-critic` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
