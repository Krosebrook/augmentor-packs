---
description: Turn meeting notes or a transcript into decisions, owned action items, open questions, and a follow-up draft
argument-hint: "[path to notes/transcript or paste]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Process these meeting notes: $ARGUMENTS

Output, in order:
1. **Decisions** (only things explicitly decided).
2. **Action items** table: Owner | Action (verb first) | Due | Source quote. Use `[unassigned]`/`[no date]` where not stated — don't assign on my behalf.
3. **Open questions / parking lot.**
4. **Follow-up message** (≤150 words) I can paste into email or chat.
Every action must trace to the notes.

Before you hand over any follow-up message, have the `draft-critic` agent review it (give it the draft and the source material the user supplied), then fix or flag what it finds. If agents can't run here, apply its checks yourself.
