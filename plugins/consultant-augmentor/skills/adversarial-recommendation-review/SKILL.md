---
name: adversarial-recommendation-review
description: "Use before a recommendation, proposal, audit, or plan goes to a client or decision maker. Stress-tests it: steelmans the opposing view, checks evidence behind each claim, finds hidden assumptions and failure modes, and rates confidence. Produces a review memo; the user decides what to change."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Adversarial Recommendation Review

## Pass 1: claims and evidence
List each recommendation and claim. For each: evidence offered, evidence quality (measured, reported, assumed), and what would falsify it.

## Pass 2: assumptions
Surface implicit assumptions (budget, adoption, data quality, vendor roadmap, staffing). Mark which ones the plan collapses without.

## Pass 3: counter-case
Steelman the strongest argument against the recommendation and the best alternative (including "do nothing" and "smaller pilot").

## Pass 4: failure modes
Pre-mortem: "It is a year later and this failed. Why?" Top 5 causes with early warning signs.

## Output
Review memo: verdict (**Go** / **Go with changes** / **Rethink**), top issues with suggested revisions, confidence per recommendation (high/medium/low with reason), and open questions `[CONFIRM]`.

## Rules
- Critique the argument, not the author. Never invent counter-evidence; mark gaps `[CHECK: …]`.
