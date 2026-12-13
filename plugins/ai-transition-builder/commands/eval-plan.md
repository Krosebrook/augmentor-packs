---
description: Create an evaluation plan, starter test cases, and graders for an LLM feature
argument-hint: "[describe the feature or path to its prompt/code]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Build an eval plan for: $ARGUMENTS

Follow the ai-evals skill. If I have sample outputs, start by reading them and proposing failure categories. Deliver: failure categories, eval case schema (JSONL), 10 starter cases covering typical/hard/edge/adversarial, a grader per criterion (code check preferred; LLM-judge prompt with explicit criteria otherwise, plus how to validate it), and a pass bar for shipping. If I point to a project directory, write the cases to `evals/cases.jsonl` there.
