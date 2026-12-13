---
name: domain-diagnostics
description: "Use when debugging DNS (records, propagation, MX/TXT/SPF), checking when a domain or SSL certificate expires, or finding a domain's registrar/nameservers. Backed by the domain-checks MCP tools."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Domain checks (DNS, RDAP, SSL)

## When to use
Use when debugging DNS (records, propagation, MX/TXT/SPF), checking when a domain or SSL certificate expires, or finding a domain's registrar/nameservers.

## Tools (MCP server `domain-checks`)
- `dns_lookup` — Resolve DNS records for a domain via Cloudflare DoH (A, AAAA, CNAME, MX, NS, TXT, SOA, CAA, SRV, HTTPS).
- `domain_registration` — RDAP (modern WHOIS) registration data: registrar, created/expiry dates, status, nameservers.
- `ssl_certificate` — Fetch the TLS certificate a host serves: issuer, validity dates, days remaining, SANs, trust status.
- `domain_report` — One-shot health report for a domain: DNS basics, registration expiry, TLS expiry, with issues flagged.

## Rules
- Call the tools for every factual answer; never invent, estimate or "fill in" API data. If a field is null, say it is unknown.
- If a tool returns `isError`, report the error message plainly and suggest the fix; do not fabricate a fallback answer.
- Mention the data source and the timestamp/date returned by the tool when presenting results.
- No credentials needed.
- Use for DNS debugging, domain/SSL expiry checks and "who is the registrar" questions.
