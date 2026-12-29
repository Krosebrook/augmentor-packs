---
description: "Rewrite patient instructions in plain language with teach-back questions and a verify list"
argument-hint: "[instructions or path] [audience, language, reading level]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Make plain-language patient education from: $ARGUMENTS

Follow the patient-education-plain-language skill. Use only the clinical content I provided; never add doses, thresholds, or warning signs I didn't supply — mark gaps `[verify: ...]`. Give the draft, an estimated reading level (labeled as an estimate), 3–5 teach-back questions, and a list of what changed from the original so I can check nothing clinical shifted.

Before you hand over the patient material, have the `plain-language-reviewer` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
