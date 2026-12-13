---
name: analytics-review
description: "Use when the user wants to analyze performance data they export or paste — YouTube/TikTok/Instagram/podcast/newsletter analytics CSVs — to find patterns (titles, topics, length, posting time, retention, CTR, open/click rates) and design next experiments. States sample sizes, avoids over-claiming, never invents benchmarks."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Analytics Review (your data only)

1. Load the file; describe columns, date range, and row count first. Ask what goal matters (growth, watch time, revenue, subscribers, opens).
2. Clean: note missing values, outliers (a viral hit can distort averages — show median too).
3. Patterns: compare groups (topic/pillar, format, length bucket, title type, weekday) on the goal metric. Report n per group; flag groups with small n as weak evidence. Correlation ≠ causation — say so.
4. Retention/CTR (if present): which pieces over/under-perform the user's own median.
5. **No external benchmarks** ("average CTR is X%") unless the user supplies a source → `[DATA NEEDED]`.
6. Next steps: 2–3 experiments with a hypothesis, the change, the metric, and how many uploads before judging.
7. Optional: write a summary markdown or chart script if the user asks (they run it).

Output: data summary → findings with n → caveats → experiments.
