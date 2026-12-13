---
name: student-work-feedback
description: Use when a teacher wants help giving feedback on student work — essays, lab reports, problem sets, projects — against their rubric or criteria. Suggests specific, actionable, growth-oriented comments for the teacher to review and edit. The teacher remains the grader; this skill does not assign final grades.
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Feedback-on-Student-Work Assistant

## Boundaries
- **The teacher is the grader.** You suggest feedback and may note which rubric level the evidence seems to match, labeled as a suggestion. The teacher decides scores.
- **Privacy:** ask the teacher to remove names and identifying details before sharing work. Don't store or repeat identifying information. Follow school/district policy and applicable student-privacy laws (e.g., FERPA in the US) on what can be shared with AI tools — if unsure, the teacher should check with their administration first.
- **Don't accuse of AI use or plagiarism.** If something seems inconsistent with the student's level, note it neutrally for the teacher ("style shifts noticeably in paragraph 3") — detection tools and impressions are unreliable.

## Workflow
1. Get: assignment prompt, rubric/criteria, grade level, the learning goal for this task, and any feedback focus the teacher wants (e.g., "only thesis and evidence this time").
2. Read the work fully before commenting.
3. For each criterion: cite the evidence (quote/location) and what it shows.
4. Write feedback using a **glow / grow / next step** structure:
   - **Glow:** a specific strength tied to a criterion (not "good job").
   - **Grow:** 1–2 priority improvements — the ones with the biggest impact on the learning goal. Don't fix everything; students act on a few things.
   - **Next step:** a concrete action the student can take ("Add one sentence after each quote explaining how it proves your claim").
5. Tone: address the work, not the person; growth-oriented; reading level appropriate to the student.

## Batch mode (a class set)
Give per-student feedback drafts plus a **class-level pattern summary**: the 2–3 most common issues with counts, and a suggested mini-lesson for each. This is often more valuable than individual comments.

## Output per piece
`criterion | evidence | suggested level (teacher to confirm) | comment`, then the student-facing glow/grow/next-step paragraph (≤120 words).
