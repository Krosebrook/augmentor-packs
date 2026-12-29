---
description: "Create an invoice tied to the quote and approved change orders, plus a payment-reminder sequence"
argument-hint: "[quote/contract, change orders, time & materials, terms]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Create an invoice from: $ARGUMENTS

Follow the invoicing-and-payments skill. Show all arithmetic, tie each line to the quote or an approved change order, flag anything over quote without approval, mark tax handling `[verify: local tax rules]`, and draft a friendly-to-firm reminder sequence. Not legal or tax advice.

Before you hand over the invoice, have the `estimate-checker` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
