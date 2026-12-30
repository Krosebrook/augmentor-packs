# Augmentor Packs documentation

New to AI? [Start here](beginners/getting-started.md). Plain-words guides: [getting started](beginners/getting-started.md) (install Claude Code and your first pack) · [first 10 minutes](beginners/first-10-minutes.md) · [glossary](beginners/glossary.md) · [troubleshooting](beginners/troubleshooting-for-beginners.md). Then install [`ai-beginner-augmentor`](packs/ai-beginner-augmentor.md).

Augmentor Packs (`augmentor-packs`) is a Claude Code plugin marketplace with fifteen coaching packs (117 skills) plus five optional MCP tool add-ons. They are built so you can do more than you could on your own, because they coach and check your work instead of doing the thinking for you.

Owner: Kyle (`@Krosebrook`) · License: MIT · Repository: `Krosebrook/augmentor-packs` ([GitHub](https://github.com/Krosebrook/augmentor-packs))

## Philosophy

An *augmentor* acts like a good mentor or reviewer. It asks questions before giving answers, gives feedback before rewriting anything, and drafts repetitive scaffolding for you to own. Concretely:

- No ghostwriting graded work: students get coaching and feedback on their own drafts.
- The teacher stays the grader: educators get feedback suggestions and zero final grades.
- Never sends messages: email, outreach, and parent notes come back as drafts for you to review and send.
- Never invents citations, standards, data, or testimonials: missing facts are marked with clear tags like `[CHECK]`, `[DATA NEEDED]`, `[TESTIMONIAL NEEDED]`, `[CONFIRM]`, and `[verify]`.

Full details: [guardrails](guardrails.md).

## Pack comparison

| Pack | For | Level | Skills | Commands | Agents | Category |
|---|---|---|---|---|---|---|
| [ai-beginner-augmentor](packs/ai-beginner-augmentor.md) | Anyone brand new to AI and Claude | Beginner | 8 | 5 | 2 | education |
| [decision-coach-augmentor](packs/decision-coach-augmentor.md) | Anyone making a choice: buying, picking a service, planning | Beginner | 4 | 5 | 2 | lifestyle |
| [student-augmentor](packs/student-augmentor.md) | Students (academic-integrity-aware) | Beginner | 8 | 5 | 2 | education |
| [office-augmentor](packs/office-augmentor.md) | Knowledge workers | Beginner | 8 | 5 | 2 | productivity |
| [ai-transition-builder](packs/ai-transition-builder.md) | Technical folks moving into building with AI | Advanced | 9 | 5 | 2 | development |
| [educator-augmentor](packs/educator-augmentor.md) | Teachers | Beginner | 8 | 5 | 2 | education |
| [solo-founder-augmentor](packs/solo-founder-augmentor.md) | Solo founders | Intermediate | 9 | 5 | 2 | business |
| [healthcare-worker-augmentor](packs/healthcare-worker-augmentor.md) | Nurses and allied health (not medical advice) | Beginner | 7 | 4 | 2 | health |
| [trades-augmentor](packs/trades-augmentor.md) | Electricians, plumbers, HVAC techs or contractors | Beginner | 8 | 5 | 2 | productivity |
| [job-seeker-augmentor](packs/job-seeker-augmentor.md) | Job seekers and career changers | Beginner | 9 | 4 | 2 | career |
| [creator-augmentor](packs/creator-augmentor.md) | Content creators | Beginner | 8 | 4 | 2 | creative |
| [parent-caregiver-augmentor](packs/parent-caregiver-augmentor.md) | Parents and family caregivers | Beginner | 9 | 5 | 2 | lifestyle |
| [designer-augmentor](packs/designer-augmentor.md) | Product, UX or UI designers | Intermediate | 7 | 4 | 2 | design |
| [engineer-augmentor](packs/engineer-augmentor.md) | Software engineers | Advanced | 8 | 4 | 2 | development |
| [consultant-augmentor](packs/consultant-augmentor.md) | Consultants, solutions architects or enablement leads | Intermediate | 7 | 4 | 2 | business |

Nineteen plugins are at version `1.4.1`, and `job-seeker-augmentor` is at version `1.5.0`. No coaching pack includes MCP servers, hooks, executables, or API tokens. Every coaching pack contains plain-text skills plus commands and subagents. `decision-coach-augmentor` uses Claude Code's built-in read-only `WebSearch` and `WebFetch` tools for dated research.

### Levels

The `Level` column estimates how much AI, technical, or domain experience a pack assumes. It is not about how smart you are:

- Beginner: no coding needed; plain language where you paste text or point to a file.
- Intermediate: assumes comfort with your field's concepts and working from your own files and numbers (or installing Node.js for the optional tool add-ons).
- Advanced: assumes coding experience with repositories, tests, and APIs.

The optional tool add-ons are Intermediate.

## Optional tool add-ons

Separate plugins that each run a small local Node.js MCP server (zero npm dependencies, no required credentials) and make outbound HTTPS requests to open public datasets. Install only the ones you want. Details: [tool add-ons](packs/tools.md).

| Plugin | What it does | Auth needed | Tools |
|---|---|---|---|
| [tools-package-health](packs/tools.md#tools-package-health) | npm/PyPI metadata, OSV vulnerabilities, health verdict | none | 3 |
| [tools-github-releases](packs/tools.md#tools-github-releases) | Releases, latest notes, changelog between tags | none (optional `GITHUB_TOKEN` env var) | 3 |
| [tools-holidays-nager](packs/tools.md#tools-holidays-nager) | Public holidays and business-day math | none | 6 |
| [tools-sec-edgar](packs/tools.md#tools-sec-edgar) | SEC filings, primary financials, XBRL history | none (optional `sec_user_agent` option) | 4 |
| [tools-domain-checks](packs/tools.md#tools-domain-checks) | DNS (DoH), RDAP registration/expiry, TLS expiry | none | 4 |

## Quickstart

Inside Claude Code:

```text
/plugin marketplace add Krosebrook/augmentor-packs
/plugin install student-augmentor@augmentor-packs
```

You can also add a local clone: `/plugin marketplace add ./augmentor-packs`. Then:

- Skills load automatically when your request matches them, or run one directly with `/<pack>:<skill>` (for example `/student-augmentor:socratic-tutor`).
- Commands are shortcuts: `/<pack>:<command> [args]` (for example `/office-augmentor:triage-inbox inbox.txt`).
- Agents are subagents: `@agent-<pack>:<agent>` (for example `@agent-ai-transition-builder:ai-code-reviewer`).

## Contents

- New to AI: [getting started](beginners/getting-started.md) · [first 10 minutes](beginners/first-10-minutes.md) · [glossary](beginners/glossary.md) · [troubleshooting for beginners](beginners/troubleshooting-for-beginners.md)
- [Installation](installation.md)
- Packs: [ai-beginner](packs/ai-beginner-augmentor.md) · [decision-coach](packs/decision-coach-augmentor.md) · [student](packs/student-augmentor.md) · [office](packs/office-augmentor.md) · [ai-transition](packs/ai-transition-builder.md) · [educator](packs/educator-augmentor.md) · [solo-founder](packs/solo-founder-augmentor.md) · [healthcare-worker](packs/healthcare-worker-augmentor.md) · [trades](packs/trades-augmentor.md) · [job-seeker](packs/job-seeker-augmentor.md) · [creator](packs/creator-augmentor.md) · [parent-caregiver](packs/parent-caregiver-augmentor.md) · [designer](packs/designer-augmentor.md) · [engineer](packs/engineer-augmentor.md) · [consultant](packs/consultant-augmentor.md)
- [Tool add-ons (optional MCP)](packs/tools.md)
- [Guardrails](guardrails.md)
- [Contributing](contributing.md)
- [Releasing](releasing.md)
- [Roadmap](roadmap.md)
- [FAQ](faq.md)
- [Changelog](../CHANGELOG.md)
