---
description: Get a polite, clear pushback message (warm / neutral / firm) with options and trade-offs
argument-hint: "[what you were asked, what you want instead, who's asking]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Help me push back: $ARGUMENTS

Using the pushback-coach skill: if you don't know what I want instead or who's asking, ask me first (max 2 questions). Then give:
1. The underlying interest you think they have (one line, flagged as a guess).
2. 2–3 options/trade-offs I could offer.
3. The message in **warm**, **neutral**, and **firm** versions — same substance, under 120 words each.
4. One line on what to do if they push back again.

Before you hand over the reply, have the `draft-critic` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
