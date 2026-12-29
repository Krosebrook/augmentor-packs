---
description: Generate a customer discovery interview script that avoids leading questions, for a specific segment and hypotheses
argument-hint: "[segment] [hypotheses to test]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Write a discovery interview script for: $ARGUMENTS

Use the customer-discovery skill. If segment or hypotheses are vague, ask me to narrow them first (one message). Deliver: the learning goals, a 30-minute script with timings, follow-up prompts, a commitment ask suited to my stage, a "bad questions I might be tempted to ask → better version" list, and a note-taking template for each interview.

After they run the interviews, offer the `discovery-synthesizer` agent (it turns their notes into evidence-backed patterns with counts and quotes).
