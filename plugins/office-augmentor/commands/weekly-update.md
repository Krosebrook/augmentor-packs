---
description: Draft a skimmable stakeholder/status update from your raw notes for the week
argument-hint: "[audience] [path to notes or paste bullet dump]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Draft my status update: $ARGUMENTS

Use the stakeholder-update format: subject with honest status (On track / At risk / Off track), TL;DR, outcome-framed progress, next up, risks with mitigation and owner, and explicit asks. ≤250 words. Use only facts in my notes; put `[CHECK: …]` where something is unclear. If my notes suggest the project is at risk but I haven't said so, point that out and ask before choosing the status.

Before you hand over the update, have the `draft-critic` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
