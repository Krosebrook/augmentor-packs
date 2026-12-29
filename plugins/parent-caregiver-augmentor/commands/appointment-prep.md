---
description: "Prepare a one-page visit summary and prioritized questions for a child's, your own, or an aging parent's appointment"
argument-hint: "[who, appointment type, notes/care log path, med list]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Prepare for this appointment: $ARGUMENTS

Follow doctor-visit-prep (or aging-parent-appointment-prep for an older relative). Use only my notes; list medications exactly as I gave them with `[CONFIRM against bottles]`. Give a one-page summary, the top 3 questions then more, logistics (forms, release of information, what to bring), and an after-visit template. No diagnoses or medication advice.

If they keep a care log, offer the `care-log-summarizer` agent (it turns the log into a dated, factual summary to bring to the visit).
