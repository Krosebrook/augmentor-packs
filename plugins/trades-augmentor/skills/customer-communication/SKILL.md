---
name: customer-communication
description: "Use when the user needs to write to a customer — appointment confirmation, running-late text, estimate follow-up, delay or bad-news message, change-order explanation, payment reminder, dispute response, or review request. Short, professional drafts in the user's voice. Never sends; never promises what the user didn't commit to."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Customer Communication

## Principles
- Short and specific: what's happening, what it means for them, what's next, who to contact.
- Match the channel (text ≈ 1–3 sentences; email can carry detail).
- No commitments the user didn't make: dates, prices, warranty, or "we'll cover it" → `[CONFIRM]`.
- Explain technical issues in plain language with one analogy at most; no jargon dumps.

## Templates (adapt)
- **On my way / running late:** ETA, apology once, option to reschedule.
- **Estimate follow-up:** reference the quote, one benefit, an easy next step, no pressure.
- **Delay:** cause (briefly), new expected date `[CONFIRM]`, what you're doing about it, options.
- **Change order:** what was found, why it matters (safety/code/function), options with prices from the user, and "nothing changes until you approve in writing".
- **Payment reminder:** friendly → firm sequence, invoice number, amount, due date, how to pay. Not legal advice on liens/collections.
- **Review request:** thank-you first, one link `[CONFIRM: review link]`, no incentives that violate platform rules.
- **Complaint:** acknowledge, facts, proposed fix, offer a call.

Give two tones (friendly / formal) when useful. The user sends.
