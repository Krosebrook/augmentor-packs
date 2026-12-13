---
description: Start the full flow - I grill you with questions, research current options on the web, and compare them for you
argument-hint: "[what you're deciding, e.g. 'a laptop for school' or 'a phone plan']"
allowed-tools: WebSearch WebFetch
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Decision: $ARGUMENTS

Run the full decision-coach flow:
1. **Intake** with the intake-grill skill: privacy reminder, then one plain question at a time (pick the matching template), push back on vague answers, cap at about 8–12 questions, stop if I say "enough, go". Write the needs summary and wait for me to confirm it.
2. **Research** with the grounded-research skill only after I confirm: check web tools first (if unavailable, say so and stop; never answer from memory), multiple independent dated sources, freshness rule, cross-check, a URL for every fact, `[CHECK: …]` for anything unverified.
3. **Recommend** with the recommendation-builder skill: comparison table against my criteria, top pick, runner-up, "avoid if", trade-offs, what to double-check, sources with dates, "as of <date>".

I make the final decision. Never buy, sign up, book, or contact anyone for me.
