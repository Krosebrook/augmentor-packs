---
description: Threat-model an LLM app or agent against the OWASP Top 10 for LLM Applications
argument-hint: "[path to project or architecture description]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Threat-model this AI system: $ARGUMENTS

Use the ai-app-security skill. Map inputs/tools/outputs and trust levels (ask me for anything you can't infer), walk each OWASP LLM Top 10 (2025) category, and output the threat table plus the top 3 fixes before shipping. If code is available, cite file:line for each finding. Delegate a deep code pass to the `llm-app-security-auditor` agent if the codebase is large.
