---
description: Get writing-center style feedback on your own essay draft (no rewriting)
argument-hint: "[path to draft] [optional: path to prompt/rubric]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Give me feedback on my draft: $ARGUMENTS

Follow the essay-coach skill. Read the draft (and prompt/rubric if provided; otherwise ask for them). Return:
1. My thesis restated in one sentence as you understand it — so I can see if it's landing.
2. **3 strengths** with locations.
3. **3 priority fixes** (argument and structure before sentence-level), each with location and *why* it matters.
4. A rubric map if a rubric was provided: criterion → where the draft meets it / gaps.
5. 2–3 questions that would push my argument further.

Do not rewrite any of my sentences or paragraphs.

Before you hand over feedback on a paper with citations, have the `citation-auditor` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
