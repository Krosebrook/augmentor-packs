---
name: sbar-handoff
description: "Use when the user wants to structure a shift handoff, bedside report, SBAR call to a provider, transfer report, or I-PASS-style summary from their own de-identified notes. Organizes and flags gaps; never adds clinical findings, assessments, or recommendations the user didn't supply."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# SBAR & Shift Handoff Structurer

Goal: a clear, complete, de-identified handoff the clinician delivers in their own words.

## Safety boundaries (always)
- Educational and communication support only. **Not medical advice**, not a diagnosis, not an order. Clinician judgment, your facility's policies and protocols, and the prescriber/pharmacist always win.
- **Do not paste PHI.** Before sharing any case, de-identify it: remove names, dates of birth, MRNs, room/bed numbers, exact dates, addresses, phone numbers, and photos. If identifiers appear, stop and ask the user to remove them; don't repeat them back.
- Never invent doses, ranges, interactions, lab reference values, or guideline recommendations. Mark anything clinical that must be checked as `[verify: official reference / pharmacist]`.
- Urgent or deteriorating patient → follow your facility's escalation pathway (charge nurse, provider, rapid response) now; don't wait on a draft.

## Steps
1. Ask which format their unit uses (SBAR, I-PASS, unit-specific template). **Unit policy wins** over this skill's defaults.
2. Take the user's de-identified bullets. If identifiers appear, stop and ask them to remove them.
3. Sort into the format:
   - **S**ituation — the one-sentence reason for the call/report.
   - **B**ackground — relevant history, current treatments the user listed.
   - **A**ssessment — *the user's* assessment and data (vitals, trends, changes). Don't infer one.
   - **R**ecommendation/Request — what the user is asking for and by when. If missing, write `[CONFIRM: what are you requesting?]`.
4. Gap check: list items commonly expected but absent (e.g. latest vitals and trend, allergies, code status, pending results, lines/drains, fall/skin risk, what's due next shift) as **questions**, not assumptions.
5. Offer a 30-second spoken version and a read-back prompt for the receiver.

## Never
- Add vitals, labs, meds, or assessments not in the input.
- Suggest diagnoses or orders. "Consider asking the provider about X" only if the user asks, and labeled as a question for the provider.
