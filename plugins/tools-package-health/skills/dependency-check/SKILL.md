---
name: dependency-check
description: "Use before adding or upgrading an npm or Python dependency, or when the user asks whether a package is maintained, deprecated, popular, or has known vulnerabilities (CVE/GHSA). Backed by the package-health MCP tools."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Package health (npm, PyPI, OSV)

## When to use
Use before adding or upgrading an npm or Python dependency, or when the user asks whether a package is maintained, deprecated, popular, or has known vulnerabilities (CVE/GHSA).

## Tools (MCP server `package-health`)
- `package_info` — Metadata for an npm or PyPI package: latest version, license, last publish date, downloads, deprecation.
- `package_vulnerabilities` — Known vulnerabilities (OSV.dev) for a package, optionally for one specific version.
- `package_health` — One-shot health check: maintenance recency, deprecation, license, popularity and vulns affecting the latest version.

## Rules
- Call the tools for every factual answer; never invent, estimate or "fill in" API data. If a field is null, say it is unknown.
- If a tool returns `isError`, report the error message plainly and suggest the fix; do not fabricate a fallback answer.
- Mention the data source and the timestamp/date returned by the tool when presenting results.
- No credentials needed.
- Supports ecosystems "npm" and "pypi". Health verdicts are heuristics from public signals, not a security audit.
