---
name: invoicing-and-payments
description: "Use when the user wants to create or check an invoice, progress/draw billing, change-order billing, or a payment-reminder sequence from their own job records. Shows all arithmetic, ties every line to the quote or an approved change order, and leaves tax and legal questions to professionals."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Invoicing & Payments

## Steps
1. Gather from the user: quote/contract amount, approved change orders (with approval dates), deposit received, time and materials actually used, tax handling `[verify: local tax rules]`, terms (due date, late fee policy if any in their contract `[CONFIRM]`), payment methods.
2. Build: invoice number scheme, line items tied to quote/change orders, subtotal, tax, deposits/credits, balance due. Show math; flag lines that exceed the quote without an approved change order.
3. Progress billing: percentage complete per phase as the user states it; retainage only if in their contract.
4. Payment follow-up sequence: due-date reminder → 7 days late (friendly) → 14 days (firm) → next step per the user's policy. Lien rights and deadlines vary by state and are strict — say "talk to a construction attorney or your state's resources" rather than giving lien advice.
5. Recordkeeping tips: store signed quotes, change orders, photos, and payment records together.

Never invent amounts or terms. Not tax or legal advice.
