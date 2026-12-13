---
name: scheduling-and-dispatch
description: "Use when the user wants to plan a day or week of jobs — sequencing, drive-time clustering, crew assignment, material pickups, inspection windows, and buffers for callbacks and emergencies. Uses the user's job list and estimates; flags conflicts rather than guessing durations."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Scheduling & Dispatch

1. Inputs: job list with location area, estimated duration, crew/skill needed, materials ready (Y/N), customer time windows, inspection appointments, the user's working hours.
2. Constraints first: fixed appointments and inspections, then long jobs in the morning, cluster by area, material pickups on the way.
3. Buffers: protect time for callbacks/emergencies (ask how much — e.g. a daily slot), and realistic travel time (user's estimate).
4. Output: day-by-day table (time, job, crew, address area, materials/prep), plus a conflicts list (double bookings, missing materials, unconfirmed customer windows `[CONFIRM]`).
5. Customer confirmation drafts via `customer-communication` (user sends).
6. Weekly review prompt: estimated vs. actual hours per job to improve future estimates.
