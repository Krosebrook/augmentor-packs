---
name: business-days
description: "Use when the user asks about public holidays in a country, whether a date is a working day, or needs deadlines/SLAs computed in business days. Backed by the holidays-nager MCP tools."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Public holidays & business days

## When to use
Use when the user asks about public holidays in a country, whether a date is a working day, or needs deadlines/SLAs computed in business days.

## Tools (MCP server `holidays-nager`)
- `holidays_list` — All public holidays for a country and year.
- `holidays_next` — Upcoming public holidays for a country in the next 365 days.
- `holidays_countries` — List country codes supported by Nager.Date.
- `business_day_check` — Is a given date a business day in a country (weekend/holiday aware)?
- `business_days_add` — Add (or subtract, with negative n) N business days to a date, skipping weekends and public holidays.
- `business_days_between` — Count business days between two dates (start exclusive, end inclusive), listing holidays skipped.

## Rules
- Call the tools for every factual answer; never invent, estimate or "fill in" API data. If a field is null, say it is unknown.
- If a tool returns `isError`, report the error message plainly and suggest the fix; do not fabricate a fallback answer.
- Mention the data source and the timestamp/date returned by the tool when presenting results.
- No credentials needed.
- Country codes are ISO 3166-1 alpha-2 (US, DE, GB). Subdivisions use ISO 3166-2 (US-CA, DE-BY).
