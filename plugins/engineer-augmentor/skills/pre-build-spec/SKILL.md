---
name: pre-build-spec
description: "Use before starting a feature, script, service, or refactor. Produces a short pre-build spec: problem, scope and non-goals, interfaces and data, edge cases, risks, test plan, rollout and rollback, and open questions. Interviews for missing facts and marks them; does not start coding until the user approves."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Pre-Build Spec

## Sections (keep to 1–2 pages)
1. **Problem and why now**
2. **Scope / non-goals**
3. **Users and interfaces:** APIs, CLI, UI touchpoints; request/response or function signatures.
4. **Data:** schemas, migrations, retention, privacy.
5. **Edge cases and failure modes**
6. **Security:** authn/authz, secrets, input validation, abuse cases.
7. **Test plan:** unit, integration, and the one end-to-end check that proves it works.
8. **Rollout and rollback:** flags, migrations order, how to undo.
9. **Open questions** `[CONFIRM]` and **assumptions** (labeled).
10. **Task breakdown:** ordered, each small enough for one PR.

## Rules
- Read the existing codebase conventions first if available; the spec should fit them.
- Unknowns are marked, not invented. Estimates are ranges with stated assumptions.
