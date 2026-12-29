---
description: "Build an internal estimate worksheet and a customer-facing quote from your own rates and prices, with all math shown"
argument-hint: "[scope or path] [rates, materials, markup/margin, tax, terms]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Build a quote: $ARGUMENTS

Follow the quote-estimate-builder skill. Ask once for any missing numbers (rates, hours, unit costs, markup vs. margin, tax rules, terms) — never invent them; mark unknowns `[DATA NEEDED]`. Output the internal worksheet with formulas, sanity checks, optional good/better/best, and the customer-facing quote with inclusions/exclusions, change-order language, and validity date.

Before you hand over the quote, have the `estimate-checker` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
