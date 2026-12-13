---
name: sec-filings
description: "Use when the user asks about a US-listed company's SEC filings, recent 8-K/10-K/10-Q, or reported financials like revenue, net income, EPS or cash. Backed by the sec-edgar MCP tools."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# SEC EDGAR

## When to use
Use when the user asks about a US-listed company's SEC filings, recent 8-K/10-K/10-Q, or reported financials like revenue, net income, EPS or cash.

## Tools (MCP server `sec-edgar`)
- `sec_lookup_company` — Resolve a ticker, CIK or company name to the SEC registrant (CIK, ticker, name).
- `sec_latest_filings` — Most recent SEC filings for a company, optionally filtered by form type (10-K, 10-Q, 8-K, S-1, 4, ...).
- `sec_key_financials` — Latest annual key financials from XBRL company facts (revenue, net income, EPS, assets, cash, ...).
- `sec_concept_history` — Annual history of one XBRL concept for a company (e.g. us-gaap:Revenues).

## Rules
- Call the tools for every factual answer; never invent, estimate or "fill in" API data. If a field is null, say it is unknown.
- If a tool returns `isError`, report the error message plainly and suggest the fix; do not fabricate a fallback answer.
- Mention the data source and the timestamp/date returned by the tool when presenting results.
- No credentials needed.
- Data is from SEC EDGAR filings as reported (XBRL). Keep requests modest (SEC limit: 10 req/s).
