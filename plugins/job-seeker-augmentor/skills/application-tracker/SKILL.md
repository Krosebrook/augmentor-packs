---
name: application-tracker
description: "Use when the user wants to organize their job search — create or update an application tracker (CSV or Markdown) with company, role, date applied, status, contacts, next action, and follow-up dates; weekly pipeline review; conversion stats from their own data."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Application Tracker

## Setup
Create `job-search/tracker.csv` (or the user's chosen path) with columns:
`company,role,link,date_found,date_applied,source,status,contact,next_action,next_action_date,salary_range_posted,notes`
Statuses: Researching → Applied → Screen → Interviewing → Offer → Accepted / Rejected / Withdrawn / Ghosted.

## Use
- Add/update rows from what the user tells you. Ask before overwriting.
- **This week:** list rows where `next_action_date` ≤ 7 days from today, overdue follow-ups, and stale applications (no update in 14+ days).
- **Weekly review:** counts by status and source, and conversion rates computed **only from the tracker's data** (say how many rows they're based on — small numbers are noisy).
- Suggest a sustainable weekly target the user chooses (e.g. applications, outreach, practice sessions) and track it.

No scraping of job boards; the user pastes links and details.
