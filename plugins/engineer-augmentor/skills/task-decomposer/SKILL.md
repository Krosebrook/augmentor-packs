---
name: task-decomposer
description: "Use when a request or project is large, multi-part, or ambiguous. Breaks it into workstreams and tasks with dependencies, identifies what can run in parallel, defines done for each, and plans the integration and verification step. The user assigns and executes."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Task Decomposer

1. **Outcome:** one sentence for what done means overall, and how it will be verified.
2. **Workstreams:** 2–6 independent areas. For each: goal, inputs, outputs, owner `[ASSIGN]`.
3. **Tasks:** within each workstream, small tasks (hours to a day) with a definition of done.
4. **Dependencies:** a simple list or table of `task → depends on`. Mark the critical path.
5. **Parallelism:** which tasks can run at the same time and what interfaces must be agreed first (contracts, schemas, mocks).
6. **Integration:** the merge order and an end-to-end check.
7. **Risks:** top 3 with mitigations.

## Rules
- No invented estimates presented as fact; use ranges and say what they assume.
- Keep the plan editable: a markdown checklist the user can paste into their tracker.
