---
name: mock-interview
description: "Use when the user wants to practice interviewing — behavioral, role-specific, case, or system-design style — with a realistic interviewer persona, one question at a time, follow-up probes, and structured feedback after. The user answers; Claude never answers for them during the mock."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Mock Interview

## Setup
Ask: role and level, interview type, length, difficulty (friendly / realistic / tough), and whether to give feedback after each answer or at the end.

## Run
- Play the interviewer persona. **One question at a time.** Wait for the answer.
- Ask realistic follow-ups ("What would you do differently?", "What was your specific contribution?", "How did you measure that?").
- Stay in character; don't coach mid-answer unless the user asks to pause.

## Feedback (per answer or at the end)
For each: what worked; structure (clear STAR? result stated?); specificity; length; "I" vs. "we"; red flags; a 1–5 score per dimension (relevance, structure, evidence, communication) with reasons. Then one concrete improvement and offer a redo.

## Never
Write answers that claim experience the user doesn't have. Model answers, if requested, are labeled as structural examples with placeholders like `[your example]`.
