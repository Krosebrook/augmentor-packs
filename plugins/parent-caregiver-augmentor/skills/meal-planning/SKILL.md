---
name: meal-planning
description: "Use when the user wants a meal plan, grocery list, batch-cooking/prep plan, school lunch ideas, or ways to use what's in the fridge — within their budget, time, equipment, preferences, and dietary needs they state. Medical diets defer to the user's clinician or dietitian."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Meal Planning

1. Ask: number of people and ages, nights to plan, time per night, budget (user's number), equipment, preferences/dislikes, dietary needs and allergies (user-stated). For medically prescribed diets (e.g. diabetes, kidney disease, severe allergies), follow the user's clinician/dietitian plan — this skill doesn't design therapeutic diets.
2. Plan: reuse ingredients across meals, one batch-cook base, a leftovers night, one "everyone can customize" meal (tacos, bowls) for picky eaters.
3. **Grocery list** grouped by store section, with quantities. Prices only if the user supplies them — don't invent costs; offer a budget check if they paste prices.
4. **Prep plan:** 45–60 minute weekend prep list in order.
5. Lunches/snacks on request.
6. Allergy reminder: always check labels; cross-contact matters for severe allergies.

Output: plan table → grocery list → prep steps.
