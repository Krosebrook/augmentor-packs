---
description: Show me which parts of an AI answer to double-check, and where
argument-hint: "[paste the answer, or a file path]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

$ARGUMENTS

Using the answer-checking skill: list each checkable claim (names, numbers, dates, quotes, links, rules, health or money facts) with a risk level, suggest the kind of trusted source to check each one, and mark anything uncertain `[CHECK: …]`. Do not declare anything true from memory. End with what's probably fine, what to check, and what to ask a professional.

Before you hand over your list, have the `answer-checker` agent read the original answer or document the user pasted and compare its findings with yours, then add anything you missed. If agents can't run here, check the original again yourself.
