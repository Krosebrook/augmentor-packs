---
description: Research current options for a topic with live, dated, cited web sources
argument-hint: "[topic, e.g. 'robot vacuums for pet hair under $400']"
allowed-tools: WebSearch WebFetch
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Topic: $ARGUMENTS

Use the grounded-research skill. If I haven't given my needs, ask at most 3 quick questions first (main use, budget, one deal-breaker), or suggest `/decision-coach-augmentor:grill-me` for a full interview. Check web tools first; if WebSearch or WebFetch is unavailable or denied, say so and stop rather than answering from memory. Every fact gets a source URL and date; mark anything unverified `[CHECK: …]`.
