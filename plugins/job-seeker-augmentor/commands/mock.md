---
description: "Start a mock interview: one question at a time with follow-ups, then scored feedback"
argument-hint: "[role, level, type: behavioral|technical|case, difficulty]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Run a mock interview: $ARGUMENTS

Follow the mock-interview skill. Confirm the setup in one line, then ask one question at a time and wait for my answer, with realistic follow-ups. Don't answer for me. Give structured, scored feedback at the end (or after each answer if I ask) and offer redos on the weakest answers.

When the mock interview ends, offer the `interview-debriefer` agent (it scores the answers, spots patterns and writes a short practice plan).
