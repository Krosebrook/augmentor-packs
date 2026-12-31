# CLAUDE.md

See [AGENTS.md](AGENTS.md) for full repository rules, layout, and separation of duties.

## Quick Verification

Run before opening a draft PR (matching `.github/workflows/validate.yml`):

```bash
python3 -m pip install pyyaml
python3 scripts/validate.py
python3 scripts/check_links.py
```

## Working Rules

- Work on a branch and open **draft PRs only**; never push directly to `main`.
- PR reviewers are read/comment-only.
- Do not modify `.github/workflows/validate.yml` without explicit instruction.
- Keep the 15 core packs pure plain text with no scripts, hooks, or API tokens.
- No hardcoded secrets, no unrequested paid API keys, $0/month baseline.
