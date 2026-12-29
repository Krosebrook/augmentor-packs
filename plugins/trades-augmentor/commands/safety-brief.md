---
description: "Generate a task-specific job hazard checklist and a 5-minute toolbox talk"
argument-hint: "[task, crew size, site conditions]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Build a safety brief for: $ARGUMENTS

Follow the job-safety-checklist skill. Break the task into steps, prompt hazards and controls (hierarchy of controls), list pre-start checks, and give a 5-minute toolbox-talk outline. State clearly that this supplements my company safety program, OSHA requirements, and manufacturer instructions.

Before you hand over the safety brief, have the `site-safety-reviewer` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
