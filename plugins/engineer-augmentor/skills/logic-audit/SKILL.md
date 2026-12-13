---
name: logic-audit
description: "Use when the user wants code checked for logical errors before they become bugs: control-flow gaps, unhandled states, off-by-one and boundary errors, data contract mismatches, race conditions, and silent failure paths. Reads and reasons; reports findings with evidence and test cases to prove them."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Logic Audit

## Checklist
- **Control flow:** every branch reachable and handled; missing `else`/default; early returns that skip cleanup.
- **Boundaries:** empty, one, many, max; off-by-one in loops and slices; inclusive vs. exclusive ranges; time zones and DST.
- **Data contracts:** types and shapes at boundaries (API, DB, queue) match on both sides; null/undefined handling; enum drift.
- **State:** impossible states representable; invalid transitions; idempotency of retries.
- **Concurrency:** check-then-act races, shared mutable state, missing awaits, unbounded parallelism.
- **Failure paths:** swallowed errors, partial writes without rollback, misleading success responses.

## Output
Per finding: `file:line → the scenario that breaks → expected vs. actual → a test case that would expose it → suggested fix`. Rate confidence (high/medium/low). Separate confirmed issues from suspicions.

## Rules
- Prefer a failing test as proof over argument.
- Do not rewrite the module; fix narrowly and let the user review.
