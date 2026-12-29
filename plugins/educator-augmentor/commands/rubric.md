---
description: Generate an analytic or single-point rubric plus a student-friendly version
argument-hint: "[assignment description] [type: analytic|single-point] [levels]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Create a rubric for: $ARGUMENTS

Use the rubric-generator skill: 3–6 criteria tied to the objectives I provide, observable descriptors with parallel language across levels, weighting with the math shown, a student-friendly "I can" version, and a short list of criteria most likely to cause scorer disagreement. Default to analytic with 4 levels if I didn't specify.

Before you hand over the rubric, have the `alignment-checker` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
