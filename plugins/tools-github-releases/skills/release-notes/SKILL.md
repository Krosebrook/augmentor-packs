---
name: release-notes
description: "Use when the user asks what changed in a GitHub project between versions, what the latest release of a repo is, or wants release notes/changelog before upgrading a dependency. Backed by the github-releases MCP tools."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# GitHub releases & changelogs

## When to use
Use when the user asks what changed in a GitHub project between versions, what the latest release of a repo is, or wants release notes/changelog before upgrading a dependency.

## Tools (MCP server `github-releases`)
- `github_list_releases` — List recent releases of a GitHub repository (newest first).
- `github_latest_release` — Get the latest published (non-prerelease) release of a repository with its notes.
- `github_changelog_between` — Changelog between two tags/refs: commits, referenced PR numbers, and release notes published in between.

## Rules
- Call the tools for every factual answer; never invent, estimate or "fill in" API data. If a field is null, say it is unknown.
- If a tool returns `isError`, report the error message plainly and suggest the fix; do not fabricate a fallback answer.
- Mention the data source and the timestamp/date returned by the tool when presenting results.
- Works without credentials; `GITHUB_TOKEN` is optional.
- Without GITHUB_TOKEN GitHub allows 60 requests/hour per IP; set a token for private repos or higher limits.
