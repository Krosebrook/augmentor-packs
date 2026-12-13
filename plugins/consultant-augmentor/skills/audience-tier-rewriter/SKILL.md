---
name: audience-tier-rewriter
description: "Use when the same findings, research, or update must go to several audiences (executives, managers, practitioners, non-technical staff). Produces tiered versions from one source of truth: same facts, different depth, vocabulary, and asks. Keeps numbers consistent across tiers and adds nothing that is not in the source."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Audience Tier Rewriter

## Tiers (adjust to the user's audiences)
- **Executive:** 5–7 lines. Decision needed, impact, risk, cost, recommendation.
- **Manager:** one page. What changes for their team, timeline, what they need to do, FAQ.
- **Practitioner/technical:** full detail, method, data, caveats, next steps.
- **All-staff/non-technical:** plain language, what it means for them, where to ask questions.

## Process
1. Extract the **fact sheet** from the source: claims, numbers, dates, decisions, owners. Every tier draws only from this sheet.
2. Write each tier; check every number matches the fact sheet.
3. Run a consistency check table: `fact → appears in tiers → wording consistent?`.

## Rules
- No new facts, numbers, or promises in any tier. Gaps are `[CHECK: …]`.
- Drafts only; the user reviews and sends.
