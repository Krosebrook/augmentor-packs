# Loxihart Ballast · Cadence Packs

[![Validate](https://github.com/Krosebrook/augmentor-packs/actions/workflows/validate.yml/badge.svg)](https://github.com/Krosebrook/augmentor-packs/actions/workflows/validate.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-026BD2)](LICENSE)

> **Not a developer? Using Claude in your browser or desktop app?** Skip the terminal commands below. Start with the [7-Day Claude Duet Quick-Start & 1-Click Downloads](https://krosebrook.github.io/duet.html) or open the [GUI guide](access/GUI.md) for 1-click `.zip` installs.

## Choose your interface

| Interface | Where you work | First step |
| --- | --- | --- |
| [GUI guide](access/GUI.md) | Web browser, desktop app, mobile app or IDE panel | Download a 1-click `.zip` skill or paste one coaching exercise. |
| [CLI guide](access/CLI.md) | Local terminal, IDE terminal or remote shell | Install one coaching pack inside Claude Code. |

Five optional stdio add-ons require a host that can launch Node.js 18+ and reach their public data sources. Without them, supply the data yourself or leave live facts unverified.

## First use

The coaching packs ask only for missing context. Delegates return gaps to the caller. The five optional MCP add-ons remain separate and require their own setup.

Try "Set this up for my workflow" with a specific task. Answer only what matters, say "skip" for a generic draft, or "reset setup" to start over. Answers stay in the task instructions. Host chat retention still applies. No automatic account sync or profile storage.

> Loxihart Suite: `Loxihart Ballast` (`loxihart-ballast`) · Architectural Role: Cadence Packs · Lexicon: *Ballast*
> Purpose: Claude Code plugin marketplace of coaching, verification, and workflow acceleration packs.

Fifteen Claude Code augmentor packs (plus five optional tool add-ons) built on one idea: augment the human, don't replace them. Every pack coaches, scaffolds, checks, and accelerates *your* work. It asks the questions a good mentor would, catches the errors a good reviewer would, and drafts the boring parts for you to own. It doesn't ghostwrite graded work, send messages on your behalf, grade your students, or invent facts and data.

Marketplace name: `augmentor-packs` · Owner: Kyle (@Krosebrook) · License: MIT

> New to AI? [Start here](docs/beginners/getting-started.md): install Claude Code and your first pack step by step, then try [`ai-beginner-augmentor`](plugins/ai-beginner-augmentor). Also: [first 10 minutes](docs/beginners/first-10-minutes.md) · [glossary](docs/beginners/glossary.md) · [troubleshooting](docs/beginners/troubleshooting-for-beginners.md).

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
| [`job-seeker-augmentor`](plugins/job-seeker-augmentor) | Job seekers and career changers | Beginner | 8 | 4 | 2 |
| [`creator-augmentor`](plugins/creator-augmentor) | Content creators | Beginner | 8 | 4 | 2 |
| [`parent-caregiver-augmentor`](plugins/parent-caregiver-augmentor) | Parents and family caregivers | Beginner | 9 | 5 | 2 |
| [`designer-augmentor`](plugins/designer-augmentor) | Product, UX, and UI designers | Intermediate | 7 | 4 | 2 |
| [`engineer-augmentor`](plugins/engineer-augmentor) | Software engineers | Advanced | 8 | 4 | 2 |
| [`consultant-augmentor`](plugins/consultant-augmentor) | Consultants, solutions architects, enablement leads | Intermediate | 7 | 4 | 2 |

**Level** = how much tech or AI experience a pack assumes (Beginner / Intermediate / Advanced); see [levels](docs/index.md#levels).

No MCP servers, hooks, executables, or API keys in any augmentor pack. Every pack is pure skills, commands, and subagents. `decision-coach-augmentor` uses Claude Code's built-in, read-only `WebSearch` and `WebFetch` tools for research (Claude Code may ask your permission).

### Optional tool add-ons (MCP)
Separate, opt-in plugins that run a local zero-dependency Node.js MCP server (Node 18+) and call public, key-free APIs. Install them only if you want live data; see [docs/packs/tools.md](docs/packs/tools.md).

| Plugin | What it does | Key needed |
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
- **Skills** load automatically when your request matches their description, or run one directly as `/<plugin>:<skill>` (e.g. `/student-augmentor:socratic-tutor`).
- **Commands** are explicit shortcuts: `/<plugin>:<command> [args]` (e.g. `/office-augmentor:triage-inbox inbox.txt`).
- **Agents** are subagents Claude can delegate to, or you can call them with `@agent-<plugin>:<agent>` (e.g. `@agent-ai-transition-builder:ai-code-reviewer`).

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
1. **You do the thinking; the pack sequences it.** Hints before answers, feedback before rewrites, questions before plans.
2. **No invented facts.** Sources, standards, statistics, testimonials, and figures come from you; gaps are marked (`[CHECK]`, `[DATA NEEDED]`, `[verify]`).
3. **Drafts, not actions.** Nothing is sent, posted, or graded on your behalf.
4. **Opinionated defaults, stated plainly** and easy to override.
5. **Not professional advice.** Legal, tax, HR, and medical questions go to qualified people.
