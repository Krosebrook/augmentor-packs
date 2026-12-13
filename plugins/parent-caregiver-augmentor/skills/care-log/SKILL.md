---
name: care-log
description: "Use when the user wants to set up or update a caregiving log for a child, parent, or relative — daily notes, symptoms, medications given, appointments, contacts, insurance/provider info, and questions for next visit — stored in a local file the user controls. Summarizes trends from entries; never interprets them medically."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Care Log

## Setup (ask before creating files)
`care/<person>-log.md` with sections:
- **Key info:** providers and phone numbers, pharmacy, insurance (last 4 digits only), allergies, advance directive location, emergency contacts.
- **Medication list:** name, strength, schedule, prescriber, start date, purpose (as told by the clinician), changes.
- **Daily log:** date, time, observation (objective where possible: "ate half of lunch", "walked to mailbox"), meds given if tracking, mood, sleep.
- **Appointments:** date, provider, purpose, outcome, follow-ups.
- **Questions for next visit.**

## Use
- Add entries from the user's notes with dates. Don't add interpretations.
- **Summaries:** "What changed in the last 2 weeks?" → list observations with dates and counts (e.g. 3 dizziness entries) and suggest bringing them to the clinician. No diagnoses.
- Privacy: keep the file local; share only what's needed; avoid full ID/insurance numbers.
- Handoff sheet for a backup caregiver: routines, meds schedule (as written), contacts, what to do in an emergency.
