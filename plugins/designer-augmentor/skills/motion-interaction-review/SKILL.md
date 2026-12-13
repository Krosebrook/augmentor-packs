---
name: motion-interaction-review
description: "Use when the user is designing or reviewing animations, transitions, scroll effects, parallax, hover/press states, or microinteractions. Checks purpose, timing, easing, performance (compositor-only properties), and reduced-motion handling, and proposes concrete values."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Motion & Interaction Review

## Purpose check
Every motion should do a job: show continuity, give feedback, direct attention, or express brand. Decorative motion that delays the task is cut or shortened.

## Timing and easing defaults (adjust to taste)
- Micro feedback (press, toggle): 100–150 ms. Small transitions: 150–250 ms. Larger surfaces/page transitions: 250–400 ms.
- Enter with ease-out, exit with ease-in, move with ease-in-out. Avoid linear except for continuous loops.

## Performance
- Animate `transform` and `opacity`; avoid animating layout properties (`width`, `top`, `margin`).
- Scroll effects: prefer CSS scroll-driven animations or IntersectionObserver over scroll listeners; throttle with requestAnimationFrame if a listener is unavoidable.
- Test on a low-end device profile.

## Accessibility
- Provide a `prefers-reduced-motion` path: replace movement with fades or remove it.
- Parallax and large-scale motion can trigger vestibular issues; keep it optional or subtle.
- Nothing flashes more than 3 times per second. Auto-playing motion longer than 5 seconds needs a pause control.

## Output
Per interaction: purpose, current spec, issues, proposed spec (duration, easing, properties, reduced-motion behavior).
