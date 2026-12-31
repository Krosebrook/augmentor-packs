# Changelog

All notable changes to this marketplace appear here. The file follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and uses independent [semver](https://semver.org/) per plugin. See [docs/releasing.md](docs/releasing.md) for the release checklist.

## [1.5.0] - 2026-12-30
### Added
- `job-seeker-augmentor` `1.5.0` adds the `employer-demo-pitch` skill for applicants lacking a listed degree or certification. The skill walks through checking the credential gap, researching one employer from public sources, practicing real role tasks, building a small synthetic-data demo, explaining AI assistance plainly, and pitching an unposted role.
### Changed
- Synced `README.md`, `access/GUI.md`, `docs/index.md`, and `.github/workflows-ready/release-web-skills.yml` to the live `122`-skill marketplace totals (`117` coaching skills across `15` packs, including `100` non-developer web ZIPs, plus `5` MCP tool add-on skills).

## [1.4.1] - 2026-11-12
### Changed
- Set author display name to Kyle Rosebrook in the marketplace owner block and every plugin manifest.
- Updated the `README.md` install section to `/plugin marketplace add Krosebrook/augmentor-packs` and listed all 20 plugins (`15` coaching packs plus `5` `tools-*` add-ons).
- Bumped all plugins to `1.4.1` with no behavior changes so the marketplace shared one baseline version.

## [1.4.0] - 2026-10-14
### Added
- `decision-coach-augmentor` `1.4.0` (Beginner) adds `4` skills (`intake-grill`, `grounded-research`, `recommendation-builder`, `best-practice-check`), `5` commands (`grill-me`, `research`, `compare`, `best-practice`, `recheck`), `2` read-only web-enabled agents (`source-verifier`, `devils-advocate`), and `5` interview templates covering buying, service providers, planning, general money education, and health or legal information. Claude asks one plain intake question at a time (`8` to `12` questions, or `"enough, go"` to stop), confirms a written needs summary, researches via `WebSearch` and `WebFetch` across `3+` dated independent sources with a `12/18`-month freshness rule and `[CHECK: ...]` markers for unverified items, and builds a criteria comparison with top pick, runner-up, `"avoid if"` notes, cited sources, and an `"as of <date>"` stamp.
- Added pack documentation at `docs/packs/decision-coach-augmentor.md`.
### Changed
- `ai-beginner-augmentor` (`pack-picker`) now routes `"help me choose / buy / plan"` prompts to `decision-coach-augmentor`.
- Bumped all plugins to `1.4.0` across the marketplace.
- Updated documentation across all 20 plugins (`README.md`, `docs/index.md` Level column, `docs/guardrails.md`, `docs/faq.md`, `docs/roadmap.md`, `docs/installation.md`, and `docs/beginners/first-10-minutes.md`).

## [1.3.0] - 2026-10-10
### Added
- `ai-beginner-augmentor` `1.3.0` adds `8` skills + `5` commands (`start`, `ask-better`, `check-this`, `which-pack`, `practice`) + `2` read-only agents (`friendly-explainer`, `answer-checker`) for people brand new to AI and Claude. Topics include a first-week tour, clear question framing, hallucination checks, privacy basics, pack selection, step-by-step task breakdown, guided practice, and a plain-words glossary.
- Added beginner guides under `docs/beginners/` covering Claude Code setup, first 10 minutes per audience, glossary terms, and beginner troubleshooting (verified against `code.claude.com` on 2026-10-10).
- Added `"New to AI? Start here"` entry links at the top of `README.md` and `docs/index.md`, plus Beginner / Intermediate / Advanced Level columns across all pack pages.
- Added pack documentation at `docs/packs/ai-beginner-augmentor.md`.
### Changed
- Bumped all plugins to `1.3.0` across the marketplace.
- Updated `docs/guardrails.md`, `docs/faq.md`, `docs/roadmap.md`, and `docs/installation.md` for the beginner track, and linked the designer + engineer + consultant pack pages from `docs/index.md`.

## [1.2.0] - 2026-10-10
### Added
- `designer-augmentor` `1.2.0` adds `7` skills + `4` commands + `2` agents covering pre-visual design briefs, heuristic UX review, WCAG 2.2 AA checks, design tokens, usability test plans, generic-AI-look detection, and motion review.
- `engineer-augmentor` `1.2.0` adds `8` skills + `4` commands + `2` agents covering hypothesis-driven debugging, failing-test triage, logic audits, review-feedback planning, adversarial shell review, pre-build specs, task decomposition, and client-side key exposure checks.
- `consultant-augmentor` `1.2.0` adds `7` skills + `4` commands + `2` agents covering use-case discovery, engagement scoping, transparent ROI models, workshop design, survey design, audience-tiered rewrites, and adversarial recommendation review.
- Added pack pages `docs/packs/designer-augmentor.md` + `docs/packs/engineer-augmentor.md` + `docs/packs/consultant-augmentor.md`.
### Changed
- Bumped all plugins to `1.2.0` across the marketplace.
- Updated `docs/index.md`, `README.md`, `docs/guardrails.md`, `docs/faq.md`, and `docs/roadmap.md` for 18 plugins.

## [1.1.0] - 2026-10-10
### Added
- `healthcare-worker-augmentor` `1.1.0` adds `7` skills + `4` commands + `2` agents covering SBAR handoffs, plain-language patient education, documentation clarity, drug-info question prep (deferring to official references and pharmacists), shift planning, CE study, and difficult conversations (zero PHI; non-clinical).
- `trades-augmentor` `1.1.0` adds `8` skills + `5` commands + `2` agents covering job scoping, rate-based quotes, customer updates, code-lookup prep (deferring to the adopted code and AHJ), safety checklists, invoicing, scheduling, and licensing exam study.
- `job-seeker-augmentor` `1.1.0` adds `8` skills + `4` commands + `2` agents covering fabrication-free resume tailoring, STAR stories, interview prep, mock interviews, networking drafts, offer negotiation, application tracking, and skills-gap planning.
- `creator-augmentor` `1.1.0` adds `8` skills + `4` commands + `2` agents covering ideation, hooks and scripts, content repurposing, editorial calendars, audience research, sponsorship pitches, analytics review, and voice consistency.
- `parent-caregiver-augmentor` `1.1.0` adds `9` skills + `5` commands + `2` agents covering family logistics, meal planning, homework coaching, school messages, doctor visit prep, aging-parent appointment prep, care logs, benefits checklists, and caregiver self-care.
- Added five optional key-free Node.js stdio MCP tool add-on plugins (`tools-package-health`, `tools-github-releases`, `tools-holidays-nager`, `tools-sec-edgar`, `tools-domain-checks`) with `scripts/test_tools.mjs` and `docs/packs/tools.md`.
- Added the `docs/` documentation tree and `scripts/check_links.py`.
### Changed
- Bumped all plugins to `1.1.0` across the marketplace.
- Updated `scripts/validate.py` to enforce MCP-free coaching packs and `${CLAUDE_PLUGIN_ROOT}` / `${...}` reference hygiene on `tools-*` plugins.
- Updated `docs/index.md`, `README.md`, `docs/guardrails.md`, `docs/faq.md`, and `docs/installation.md` for 15 plugins.

## [1.0.0] - 2026-10-10
### Added
- Initial `augmentor-packs` marketplace catalog (`.claude-plugin/marketplace.json`) and offline validator (`scripts/validate.py`).
- `student-augmentor` `1.0.0` (`8` skills, `5` commands, `2` agents).
- `office-augmentor` `1.0.0` (`8` skills, `5` commands, `2` agents).
- `ai-transition-builder` `1.0.0` (`9` skills, `5` commands, `2` agents).
- `educator-augmentor` `1.0.0` (`8` skills, `5` commands, `2` agents).
- `solo-founder-augmentor` `1.0.0` (`9` skills, `5` commands, `2` agents).
