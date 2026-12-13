---
name: ux-heuristic-review
description: "Use when the user shares a screen, mockup, screenshot, flow description, or URL notes and wants a UX critique. Runs a structured heuristic evaluation (Nielsen's 10 plus task-flow checks), rates severity, and gives specific fixes. Reviews; does not redesign unless asked."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# UX Heuristic Review

## Setup
Ask (or infer and label as assumption): who is the user, what task are they trying to finish, on what device?

## Pass 1: task walk-through
Walk the primary task step by step. At each step note: what the user must notice, decide, and do; where they could hesitate or err.

## Pass 2: heuristics
Check against: visibility of status; match with real-world language; user control and undo; consistency and standards; error prevention; recognition over recall; flexibility/shortcuts; aesthetic and minimal design (signal vs. noise); error recovery messages; help and documentation.
Also check: empty, loading, error, and success states; destructive actions confirmed; form labels and inline validation; touch targets (at least 24x24 CSS px, 44 recommended on touch).

## Output
Table: `#  | Where | Issue | Heuristic | Severity (0–4) | Suggested fix`. Sort by severity. Then: top 3 fixes worth doing first, and what you could not assess from the material given `[CHECK: …]`.

## Rules
- Quote or point to the exact element. No generic advice.
- Severity is a judgment; say why for anything rated 3–4.
- Heuristic review is not user research. Recommend a usability test for any high-severity, high-uncertainty finding.
