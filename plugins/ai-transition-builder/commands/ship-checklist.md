---
description: Pre-ship checklist for an AI prototype — scope, evals, errors, cost, security, demo
argument-hint: "[path to project or short description]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Run a pre-ship check on: $ARGUMENTS

If a path is given, inspect the code. Go through and mark each ✅/⚠️/❌ with evidence:
1. Demo sentence is clear and the core flow works end to end.
2. Eval set exists and was run; pass rate recorded.
3. API keys from env/secrets, not in code or git history (check `.gitignore`; grep for likely key patterns).
4. Timeouts, retries with backoff, and output validation on model calls.
5. Cost guardrails: max tokens, rate/budget limits.
6. Untrusted input handling and confirmation for side-effecting actions.
7. Logging of model calls and errors.
8. README with what it does, how to run it, known limitations.
End with the 3 most important things to fix before showing it to anyone.

Before you hand over the checklist for a change an AI assistant wrote or edited, have the `ai-code-reviewer` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
