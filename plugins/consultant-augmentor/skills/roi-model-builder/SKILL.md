---
name: roi-model-builder
description: "Use when building a business case or ROI model for an AI, automation, or software initiative. Builds a transparent model (baseline, benefits, costs, adoption ramp, sensitivity) from user-supplied inputs, with every assumption visible and conservative/expected/optimistic scenarios. Never invents benchmarks or results."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# ROI Model Builder

## Structure
1. **Baseline:** current process volume, time per unit, fully loaded cost per hour, error rate and cost per error. All inputs from the user; missing ones `[DATA NEEDED]`.
2. **Benefits:** time saved (hours x rate x realization factor; not every saved hour becomes value), error reduction, revenue effects (only with a stated mechanism), risk reduction (qualitative unless quantified by the user).
3. **Costs:** licenses/usage, implementation, integration, change management and training, ongoing support, and internal time.
4. **Adoption ramp:** month-by-month adoption percentage, not 100% on day one.
5. **Outputs:** net benefit by period, payback period, ROI %, and NPV if the user gives a discount rate.
6. **Sensitivity:** conservative / expected / optimistic, and which 2–3 inputs swing the result most.

## Delivery
Offer a spreadsheet layout (inputs tab, calculations tab, summary tab) with formulas spelled out, so the user can audit every number.

## Rules
- No industry benchmarks or vendor claims unless the user supplies the source; otherwise `[CHECK: source]`.
- Label the model as an estimate; show the formula for every output.
