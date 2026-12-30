# Augmentor Packs

[![Validate](https://github.com/Krosebrook/augmentor-packs/actions/workflows/validate.yml/badge.svg)](https://github.com/Krosebrook/augmentor-packs/actions/workflows/validate.yml) [![Release](https://img.shields.io/github/v/release/Krosebrook/augmentor-packs?color=026BD2)](https://github.com/Krosebrook/augmentor-packs/releases) [![License: MIT](https://img.shields.io/badge/license-MIT-026BD2)](LICENSE)

Fifteen practical AI coaching packs built around one simple idea: help you think through decisions and check your own work without taking over or writing for you.

## What this helps you do

Instead of spitting out generic copy you have to fix later, each pack acts like a sharp, patient coach tailored to your role:

- Everyday life and learning: packs for complete AI beginners, students (respecting academic integrity), parents and caregivers, job seekers, and big buying decisions.
- Work and trades: packs for office teams, teachers (you stay the grader), nurses and healthcare staff (workflow help, never medical advice), contractors, tradespeople, creators or solo founders.
- Technical roles: packs for designers, software engineers, consultants or builders learning to ship with AI.

Every pack asks the questions a good mentor would ask, catches mistakes a good reviewer would catch, and drafts the tedious structure so you own the final call.

## Is this safe and up to date?

- No ghostwriting or hidden actions: nothing is sent, posted, or graded on your behalf.
- No invented facts: when a fact, price, or source is missing, the pack flags it clearly (`[CHECK]` or `[DATA NEEDED]`) instead of making something up.
- Zero code required for the core packs: all 15 coaching packs are pure plain-text instructions with no hidden scripts, hooks, or API tokens.
- Verified in December 2026: every pack is checked automatically by CI on every change.

## How to start (no coding required)

1. If you use Claude in your web browser or desktop app, open the [7-Day Claude Duet Quick-Start](https://krosebrook.github.io/duet.html) or the [GUI guide](access/GUI.md) to grab a single-file `.zip` starter pack.
2. If you are brand new to AI and want a step-by-step walkthrough, start with [docs/beginners/getting-started.md](docs/beginners/getting-started.md) and try `ai-beginner-augmentor`.

## Under the hood (for developers)

For engineers installing packs via Claude Code or adding the five optional Node.js MCP data add-ons, the full catalog and commands are below.

Marketplace name: `augmentor-packs` · Owner: Kyle (`@Krosebrook`) · License: MIT

Documentation: [docs/index.md](docs/index.md) ([installation](docs/installation.md) · [packs](docs/index.md#pack-comparison) · [guardrails](docs/guardrails.md) · [contributing](CONTRIBUTING.md) · [releasing](docs/releasing.md) · [roadmap](docs/roadmap.md) · [FAQ](docs/faq.md) · [changelog](CHANGELOG.md))

| Plugin | For | Level | Skills | Commands | Agents |
|---|---|---|---|---|---|
| [`ai-beginner-augmentor`](plugins/ai-beginner-augmentor) | Anyone brand new to AI and Claude | Beginner | 8 | 5 | 2 |
| [`decision-coach-augmentor`](plugins/decision-coach-augmentor) | Anyone making a choice: buying, picking a service, planning (grills you, then researches with dated web sources) | Beginner | 4 | 5 | 2 |
| [`student-augmentor`](plugins/student-augmentor) | Students (academic-integrity-aware) | Beginner | 8 | 5 | 2 |
| [`office-augmentor`](plugins/office-augmentor) | Knowledge workers | Beginner | 8 | 5 | 2 |
| [`ai-transition-builder`](plugins/ai-transition-builder) | Technical folks moving into building with AI | Advanced | 9 | 5 | 2 |
| [`educator-augmentor`](plugins/educator-augmentor) | Teachers (you stay the grader) | Beginner | 8 | 5 | 2 |
| [`solo-founder-augmentor`](plugins/solo-founder-augmentor) | Solo founders | Intermediate | 9 | 5 | 2 |
| [`healthcare-worker-augmentor`](plugins/healthcare-worker-augmentor) | Nurses and allied health (not medical advice) | Beginner | 7 | 4 | 2 |
| [`trades-augmentor`](plugins/trades-augmentor) | Electricians, plumbers, HVAC techs, contractors | Beginner | 8 | 5 | 2 |
| [`job-seeker-augmentor`](plugins/job-seeker-augmentor) | Job seekers and career changers | Beginner | 9 | 4 | 2 |
| [`creator-augmentor`](plugins/creator-augmentor) | Content creators | Beginner | 8 | 4 | 2 |
| [`parent-caregiver-augmentor`](plugins/parent-caregiver-augmentor) | Parents and family caregivers | Beginner | 9 | 5 | 2 |
| [`designer-augmentor`](plugins/designer-augmentor) | Product, UX or UI designers | Intermediate | 7 | 4 | 2 |
| [`engineer-augmentor`](plugins/engineer-augmentor) | Software engineers | Advanced | 8 | 4 | 2 |
| [`consultant-augmentor`](plugins/consultant-augmentor) | Consultants, solutions architects, enablement leads | Intermediate | 7 | 4 | 2 |

Totals across the 15 coaching packs: 117 skills (100 non-developer web skills + 17 developer skills), 69 slash commands, and 30 subagents, plus 5 optional MCP tool add-ons (122 skills across 20 plugins). Level indicates how much tech or AI experience a pack assumes (Beginner / Intermediate / Advanced); see [levels](docs/index.md#levels).

No MCP servers, hooks, executables, or API tokens in any augmentor pack. Every pack is pure skills, commands or subagents. `decision-coach-augmentor` uses Claude Code's built-in, read-only `WebSearch` and `WebFetch` tools for research (Claude Code may ask your permission).

### Optional tool add-ons (MCP)
Separate, opt-in plugins that run a local zero-dependency Node.js MCP server (Node 18+) and call public, open APIs. Install them only if you want live data; see [docs/packs/tools.md](docs/packs/tools.md).

| Plugin | What it does | Auth needed |
|---|---|---|
| [`tools-package-health`](plugins/tools-package-health) | npm/PyPI metadata, OSV vulnerabilities, health verdict | none |
| [`tools-github-releases`](plugins/tools-github-releases) | Releases, latest notes, changelog between tags | none (optional `GITHUB_TOKEN` env var) |
| [`tools-holidays-nager`](plugins/tools-holidays-nager) | Public holidays and business-day math | none |
| [`tools-sec-edgar`](plugins/tools-sec-edgar) | SEC filings, primary financials, XBRL history | none (optional `sec_user_agent` option) |
| [`tools-domain-checks`](plugins/tools-domain-checks) | DNS (DoH), RDAP registration/expiry, TLS expiry | none |

## Install in Claude Code (CLI)

Inside Claude Code:

```
# 1. Add the marketplace
/plugin marketplace add Krosebrook/augmentor-packs

# 2. Install any pack: <plugin-name>@<marketplace-name>
/plugin install ai-beginner-augmentor@augmentor-packs   # new to AI? start here
/plugin install decision-coach-augmentor@augmentor-packs   # help deciding what to buy, pick, or plan
/plugin install student-augmentor@augmentor-packs
/plugin install office-augmentor@augmentor-packs
/plugin install ai-transition-builder@augmentor-packs
/plugin install educator-augmentor@augmentor-packs
/plugin install solo-founder-augmentor@augmentor-packs
/plugin install healthcare-worker-augmentor@augmentor-packs
/plugin install trades-augmentor@augmentor-packs
/plugin install job-seeker-augmentor@augmentor-packs
/plugin install creator-augmentor@augmentor-packs
/plugin install parent-caregiver-augmentor@augmentor-packs
/plugin install designer-augmentor@augmentor-packs
/plugin install engineer-augmentor@augmentor-packs
/plugin install consultant-augmentor@augmentor-packs

# Optional tool add-ons (run local MCP servers)
/plugin install tools-package-health@augmentor-packs
/plugin install tools-github-releases@augmentor-packs
/plugin install tools-holidays-nager@augmentor-packs
/plugin install tools-sec-edgar@augmentor-packs
/plugin install tools-domain-checks@augmentor-packs
```

From a shell, the equivalent CLI commands are `claude plugin marketplace add <path-or-owner/repo>` and `claude plugin install <name>@augmentor-packs`. Run `/reload-plugins` (or start a new session) after installing.

## Using a pack
- Skills load automatically when your request matches their description, or run one directly as `/<plugin>:<skill>` (e.g. `/student-augmentor:socratic-tutor`).
- Commands are explicit shortcuts: `/<plugin>:<command> [args]` (e.g. `/office-augmentor:triage-inbox inbox.txt`).
- Agents are subagents Claude can delegate to, or you can call them with `@agent-<plugin>:<agent>` (e.g. `@agent-ai-transition-builder:ai-code-reviewer`).

## Layout

```
augmentor-packs/
├── .claude-plugin/marketplace.json   # marketplace catalog
├── plugins/
│   └── <plugin>/
│       ├── .claude-plugin/plugin.json
│       ├── skills/<skill>/SKILL.md
│       ├── commands/*.md
│       ├── agents/*.md
│       ├── .mcp.json + server.mjs   # tools-* plugins only
│       └── README.md
├── docs/                            # documentation
├── scripts/validate.py              # offline schema/frontmatter checks
├── scripts/check_links.py           # relative-link checker
├── scripts/test_tools.mjs           # live stdio test of the tools-* MCP servers
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Validate

```
claude plugin validate .                       # marketplace + every plugin.json
claude plugin validate ./plugins/<plugin>      # one plugin, including skills/agents/commands
python3 scripts/validate.py                    # offline checks (no Claude Code needed)
python3 scripts/check_links.py                 # relative Markdown links
node scripts/test_tools.mjs                    # live MCP stdio test (network)
```

## Design principles
1. You do the thinking while the pack sequences it: Hints before answers, feedback before rewrites, questions before plans.
2. No invented facts: Sources, standards, statistics, testimonials or figures come from you; gaps are marked (`[CHECK]`, `[DATA NEEDED]`, `[verify]`).
3. Drafts, not actions: Nothing is sent, posted, or graded on your behalf.
4. Opinionated defaults, stated plainly and easy to override.
5. Not professional advice: Legal, tax, HR or medical questions go to qualified people.
