---
name: ai-look-detector
description: "Use when the user wants a UI, landing page, illustration prompt, or icon set checked for the generic \"AI-generated\" look: default gradients, interchangeable hero layouts, emoji or mixed icon sets, filler copy, and visual cliches. Lists the tells and suggests deliberate alternatives grounded in the brief."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# AI-Look Detector

Generic output is a symptom of missing decisions. This skill names the defaults and asks what the deliberate choice would be.

## Tells to check
- **Layout:** centered hero, three-feature card row, testimonial carousel, CTA band, all at equal weight; no clear focal point.
- **Color:** purple-to-blue gradients, glassmorphism everywhere, low-contrast gray-on-gray, accent used on everything.
- **Type:** one family at three sizes; no scale; all-caps eyebrow labels on every section.
- **Icons:** mixed libraries or styles, emoji as icons, icons that decorate rather than inform, inconsistent stroke width or grid.
- **Copy:** "Unlock", "Seamless", "Elevate", "Supercharge", vague benefits with no specifics, invented stats or logos.
- **Imagery:** stock 3D blobs, generic people at laptops, inconsistent illustration styles.

## Output
For each tell found: `where → the default → why it reads generic → a deliberate alternative tied to the brief`. End with the 3 changes that would add the most character.

## Rules
- Taste is the user's. Offer options, not a mandate.
- Flag any statistic, logo, or testimonial that looks invented: `[CHECK: source]`.
