---
description: Build a blueprint-first quiz with answer key, rationales, and misconception-targeted distractors
argument-hint: "[topic/objectives] [number of items] [item types] [optional: path to materials]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Build a quiz for: $ARGUMENTS

Use the assessment-builder skill. Show the blueprint first and proceed after showing it (I'll adjust if needed). Then output the student version and a separate teacher key with rationales and the misconception each distractor targets. Mark any item based on general knowledge rather than my materials as `[verify]`. If I gave a materials path, build only from it.

Before you hand over the assessment, have the `alignment-checker` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.

Before you hand over the assessment, have the `bias-accessibility-reviewer` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
