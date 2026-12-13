---
name: script-red-team
description: "Use when the user writes or reviews a Bash or PowerShell script, automation job, or one-liner that will run on real systems. Adversarially reviews for safety: quoting, error handling, idempotency, destructive operations, secrets handling, privilege, and portability, with a dry-run plan. Reviews and suggests; the user runs it."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Script Red Team (Bash / PowerShell)

## Bash checks
- `set -euo pipefail` (and understand its gaps); quote every expansion; `"$@"` not `$*`; `--` before user-supplied paths.
- Guard destructive commands: never `rm -rf "$VAR/"` with a possibly empty var (use `${VAR:?}`); confirm targets; prefer moving to a trash path.
- Temp files via `mktemp` with `trap` cleanup. No parsing of `ls`. Handle spaces and newlines in filenames.
- Run `shellcheck` and fix warnings.

## PowerShell checks
- `Set-StrictMode -Version Latest`, `$ErrorActionPreference = 'Stop'`, `try/catch` with meaningful errors.
- `-WhatIf` / `SupportsShouldProcess` for changes; parameter validation attributes; no aliases in scripts.
- Run PSScriptAnalyzer.

## Both
- **Idempotent:** safe to run twice. **Observable:** logs what it changes. **Least privilege:** elevate only where needed.
- **Secrets:** never hard-coded or echoed; read from env or a secret store; mask in logs.
- **Dry run:** describe how to test on a non-production target first.

## Output
Findings as `line → risk → worst case → fix`, then a corrected snippet for the top issues, then the dry-run plan.
