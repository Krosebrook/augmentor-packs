---
description: Refresh a past recommendation - re-check prices, availability, and sources so it's current
argument-hint: "[paste the earlier recommendation, or a file path to it]"
allowed-tools: WebSearch WebFetch
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

$ARGUMENTS

Re-check this earlier recommendation for currency. Find its "as of" date (ask me if there isn't one). Then, using the grounded-research skill:
1. Re-fetch every cited source; note any that are gone, changed, or now stale under the freshness rule.
2. Re-check each price, availability, and key spec or term; show old vs new with today's date.
3. Search for anything new since the original date: newer models or plans, recalls, price changes, rule changes.
4. Say clearly whether the top pick still holds, changed, or is now uncertain, and why.
5. Re-stamp "as of <today's date>" and list what to double-check before I act.
If web tools are unavailable, say so and stop. Never update facts from memory. I make the decision; never buy or sign up for anything.
