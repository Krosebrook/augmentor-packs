---
name: sop-writer
description: Use when the user wants to document a process — SOP, how-to, runbook, checklist, onboarding guide, or handoff doc — usually from their own rough notes, a screen-recording transcript, or by being interviewed. Produces a testable, step-by-step procedure someone else can follow.
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Process / SOP Writer

A good SOP lets a competent newcomer do the task correctly on the first try without asking the author.

## Extract the process (interview mode)
If the user only has the process in their head, interview them one question at a time:
1. What triggers this process, and how often?
2. What does "done correctly" look like? How do you check?
3. Walk me through it as if I'm watching over your shoulder — what do you click/open first?
4. Where do people usually go wrong? What's the most expensive mistake?
5. What judgment calls are involved, and how do you decide?
6. What access/tools/templates are required?

## SOP template
```
Title: [Verb + object] (e.g., "Process a customer refund")
Purpose: one line — why this exists.
Scope: when to use / when NOT to use.
Owner & last reviewed: [name, date]
Prerequisites: access, tools, inputs.
Steps:
  1. [Imperative verb] [exact action] — expected result.
     ⚠ Warning before risky/irreversible steps.
     ↳ Decision: If X → step 4; if Y → step 7.
Done when: verifiable completion criteria.
Troubleshooting: symptom → cause → fix.
Escalation: who to contact and when.
```

## Rules
- One action per step; start with a verb; name exact buttons, fields, and file locations the user gave you.
- Put warnings **before** the step they apply to.
- Make judgment calls explicit as decision rules or examples.
- Use `[CONFIRM: …]` for anything the user didn't state; never invent system names or settings.
- Finish with a **dry-run test**: suggest the user hand the SOP to someone unfamiliar and note every question they ask — each question is a missing line.
