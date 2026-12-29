---
description: Run a retrieval-practice quiz on a topic or notes file, grading your answers one at a time
argument-hint: "[topic or path to notes] [number of questions]"
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

Run an active-recall quiz for me on: $ARGUMENTS

1. If a file path is given, read it and build questions only from its contents. If only a topic is given, ask me for my notes or confirm the scope (course, chapter) before starting.
2. Default to 8 questions unless I gave a number. Mix recall, application, and "explain why" questions.
3. Ask **one question at a time**. Wait for my answer. Don't reveal the answer before I respond.
4. After each answer: mark it Correct / Partly / Incorrect, give a one-to-two sentence explanation, and note the topic.
5. At the end: score, a list of topics I missed, and offer to turn the misses into flashcards (Anki tab-separated format).

If they want a full timed mock exam, offer the `practice-examiner` agent (it builds and grades one from their own course materials).
