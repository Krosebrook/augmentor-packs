---
description: Turn your notes into high-quality flashcards in Anki-importable format
argument-hint: "[path to notes or pasted notes]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Make flashcards from: $ARGUMENTS

Follow the active-recall-coach card rules: one idea per card, prefer "why/how/difference" prompts, use cloze for definitions and formulas, and source only from my notes (mark anything you add as `[added — verify]`).

Output:
1. A markdown preview table of the cards.
2. The same cards as tab-separated lines `front<TAB>back<TAB>tags` in a code block. If I gave a file path, also write them to `<notes-name>.cards.tsv` next to the notes.
3. One line on how to import into Anki (File → Import, separator: Tab).
