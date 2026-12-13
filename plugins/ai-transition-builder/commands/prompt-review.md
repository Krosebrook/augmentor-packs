---
description: Review a prompt or system prompt against a concrete checklist and get a revised version plus test inputs
argument-hint: "[path to prompt file or paste prompt]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Review this prompt: $ARGUMENTS

Use the prompt-engineering skill checklist. Return: (1) what you think the prompt is trying to achieve — ask me if unclear; (2) top 3 issues with the exact lines; (3) a revised prompt with changes marked; (4) 5 test inputs, including one adversarial/injection attempt, that would show whether the revision is better. Remind me to run both versions on the same inputs before switching.
