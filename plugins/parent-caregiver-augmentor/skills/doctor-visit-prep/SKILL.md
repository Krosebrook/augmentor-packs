---
name: doctor-visit-prep
description: "Use when the user wants to prepare for a medical appointment for a child, themselves, or a family member — symptom timeline, medication list, questions to ask, and a one-page summary to bring — or to draft a portal message to a clinic. Organizes the user's notes; never diagnoses or recommends treatment."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Doctor Visit Prep

## Boundaries
Not medical, legal, financial, or benefits advice. Doctors, pharmacists, social workers, elder-law attorneys, benefits counselors, and the school are the authorities; this skill helps you prepare and organize. Eligibility rules, coverage, and program names vary by country/state — mark them `[verify: official source / professional]`. Emergencies: call your local emergency number.

## Build
1. From the user's notes: main concern in one sentence; **symptom timeline** (when it started, frequency, triggers, what helps, what they've tried); relevant history; current medications/supplements with doses **as the user lists them** `[CONFIRM against bottles]`; allergies.
2. **Top 3 questions** first (time is short), then more: What could be causing this? What tests and why? What should we watch for, and when should we call or go to urgent care? What are the options and trade-offs? When is follow-up?
3. One-page summary for the clinician.
4. After the visit: a template to record what was said, new instructions, and follow-ups (feeds care-log).
5. Portal messages: concise, one issue, clear question. Urgent symptoms → call the clinic/emergency services, not a portal message.

Never suggest a diagnosis, medication, or dose.
