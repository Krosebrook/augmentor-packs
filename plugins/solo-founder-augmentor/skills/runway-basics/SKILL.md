---
name: runway-basics
description: Use when a founder wants to understand their cash runway, burn rate, break-even point, simple financial projections, or the effect of a decision (hire, price change, tool spend) on runway. Does transparent math only from numbers the founder provides; not tax, legal, or investment advice.
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Financial Basics & Runway

## Definitions (use these precisely)
- **Gross burn:** total cash out per month.
- **Net burn:** cash out − cash in per month.
- **Runway (months):** current cash ÷ average net burn (use a recent 3-month average if the founder has it).
- **Break-even:** monthly revenue (after variable costs) ≥ monthly fixed costs.
- **Gross margin:** (revenue − direct cost to deliver) ÷ revenue.
- **Contribution per customer:** price − variable cost per customer.

## Rules
- **Only the founder's numbers.** Ask for: cash in bank, monthly fixed costs (itemized), variable costs per customer/sale, current revenue and its trend, founder salary/draw, known one-off costs, and expected tax set-asides if they know them.
- Show **every formula** and intermediate result; if a code tool is available, compute in a script or spreadsheet the founder can reuse, rather than mental math.
- Separate **committed** from **hoped-for** revenue; base case uses committed only.
- **Not tax/legal/investment advice** — recommend an accountant for taxes, entity, and payroll questions.

## Standard outputs
1. **Runway snapshot:** cash, gross burn, net burn, runway months, and the date cash hits zero / hits a safety floor (default floor: 3 months of fixed costs — adjustable).
2. **Scenarios:** base (committed only), downside (revenue −X%, costs +Y%), upside — X/Y chosen with the founder.
3. **Break-even:** customers or revenue needed at current pricing and margins.
4. **Decision impact:** "If I hire a contractor at $Z/month starting in month N, runway changes from A to B months."
5. **12-month month-by-month table** exported as CSV.

## Warning lights to flag
Runway < 6 months without a funded plan; revenue concentrated in one customer; growing burn without growing revenue; founder not paying themselves enough to be sustainable.
