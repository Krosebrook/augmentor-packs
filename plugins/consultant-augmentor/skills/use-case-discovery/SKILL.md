---
name: use-case-discovery
description: "Use when running or preparing an AI (or automation) use-case discovery session with a team or client. Structures the session, captures candidate use cases, and scores them on value, feasibility, data readiness, and risk into a ranked backlog. Uses only what participants provide; never invents use cases as client facts."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Use-Case Discovery

## Prepare
- Goals of the session, who attends (roles, not names), and the decision it should produce.
- Pre-read questions: top time sinks, repetitive work, decisions made with poor information, customer pain points.

## Run (90 minutes typical)
1. Context and guardrails (10 min).
2. Pain-point harvest by workflow (30 min): who, what, how often, how long, what it costs when it goes wrong.
3. Use-case framing (20 min): "When [trigger], [role] needs [outcome] so that [value]".
4. Scoring (20 min) and next steps (10 min).

## Scoring rubric (1–5 each)
Value (time, revenue, risk reduction) · Feasibility (tech maturity, integration effort) · Data readiness (exists, accessible, quality) · Risk (privacy, compliance, error impact; scored inversely) · Adoption (willing owner, workflow fit).
Priority = weighted sum; weights agreed with the sponsor and shown.

## Output
Ranked backlog table, top 3 with a one-paragraph pilot concept each, data/access questions `[DATA NEEDED]`, and owners `[ASSIGN]`.

## Rules
- Numbers (hours, volumes, costs) come from participants; mark unknowns `[DATA NEEDED]`.
- Example use cases may be offered as prompts, clearly labeled as examples, not findings.
