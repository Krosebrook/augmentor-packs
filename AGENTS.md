# AGENTS.md

Operating instructions for coding agents and PR reviewers working in `Krosebrook/augmentor-packs`.

## Repository Overview

- Marketplace of 15 plain-text AI coaching packs (117 skills, 69 slash commands, 30 subagents) with zero scripts, hooks, or API tokens in the core packs, plus 5 optional zero-dependency Node.js (18+) MCP tool add-ons (`tools-package-health`, `tools-github-releases`, `tools-holidays-nager`, `tools-sec-edgar`, `tools-domain-checks`).
- Key directories: `plugins/`, `scripts/` (`validate.py`, `check_links.py`), `docs/`, `access/`, `workflows-ready/`, `.claude-plugin/`, `.github/`.

## Build and Validation Commands

Match `.github/workflows/validate.yml` (Python 3.12, Node 22):

```bash
python3 -m pip install pyyaml
python3 scripts/validate.py
python3 scripts/check_links.py
```

## Separation of Duties

- **Coding agents**: Work on a feature/chore branch and open **draft PRs only**. Never push directly to `main` and never self-approve or merge PRs.
- **PR reviewers**: Read-only / comment-only. Verify manifest validity, relative links, and coaching guardrails without pushing commits.

## Do-Not-Touch Boundaries

- Do **not** overwrite or weaken `.github/workflows/validate.yml`.
- Keep core coaching packs pure plain-text instructions (no embedded executables, hooks, or tokens).
- Keep missing facts flagged as `[CHECK]` or `[DATA NEEDED]` rather than inventing figures or sources.

## Security and Cost Baseline

- Zero hardcoded secrets or tokens (`GITHUB_TOKEN` is optional env-only for `tools-github-releases`).
- Zero unrequested paid API keys; maintain a $0/month baseline.
