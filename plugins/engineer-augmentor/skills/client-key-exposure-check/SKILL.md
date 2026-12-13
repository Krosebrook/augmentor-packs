---
name: client-key-exposure-check
description: "Use when the user builds a front-end, browser extension, mobile app, static site, or prototype that calls a paid or privileged API. Finds API keys and secrets exposed to the client, explains the risk, and outlines a fail-closed server-side proxy pattern with rate limits and origin checks. Reviews and advises; never handles real secrets."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Client-Side Key Exposure Check

Anything shipped to a browser or app bundle is public. "Hidden" env vars in front-end builds (`VITE_`, `NEXT_PUBLIC_`, `REACT_APP_`) are embedded in the bundle.

## Find
- Search source and build output for key-like strings and provider SDK init with literal keys; env vars with public prefixes that hold secrets; keys in localStorage or query strings.
- Ask the user to rotate any real key found. Do not repeat the key back in full.

## Fix pattern: thin server-side proxy
- Client calls your endpoint (serverless function, edge worker, small server); the endpoint holds the key in server-side secrets and calls the provider.
- **Fail closed:** missing config, bad origin, or exceeded limits return an error; never fall back to a client key.
- Allowlist origins, validate and cap request size, restrict which provider endpoints/models can be called, rate-limit per user/IP, and log usage without logging secrets.
- Add a spending cap or alert at the provider.

## Output
Findings (`file:line → what is exposed → risk`), the proxy design for their stack, and a verification checklist (bundle grep shows no keys; requests without a valid origin fail).

## Rules
- Never ask the user to paste a real secret. Use placeholders like `<API_KEY>`.
