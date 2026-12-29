---
description: Get a spreadsheet formula (Excel/Google Sheets) with a plain-English explanation, edge cases, and a hand-check
argument-hint: "[what you want to calculate, app, and column layout]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

I need a spreadsheet formula: $ARGUMENTS

Follow the spreadsheet-helper skill. If my app/version or column layout is missing, ask for exactly what's missing first (one short question). Then give: the formula and target cell, a piece-by-piece explanation, edge cases (blanks, missing matches, text-numbers), a fallback for older Excel if you used dynamic-array functions, and one row I can check by hand.

Before you hand over changes to a workbook they exported, have the `formula-auditor` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
