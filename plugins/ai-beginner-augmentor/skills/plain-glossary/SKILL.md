---
name: plain-glossary
description: "Use when a beginner asks what an AI or tech word means, or seems confused by jargon: AI, model, prompt, chatbot, Claude Code, terminal, plugin, marketplace, skill, command, agent, token, context, hallucination, MCP, install, repository, and similar. Explains each in one or two plain sentences with an everyday comparison, without new jargon."
---

## First use in this task

When steps depend on the interface, include any missing context in the same question. Distinguish GUI clicks or taps from CLI commands, web from desktop or mobile apps, and the device from the execution environment. A browser or IDE may contain a remote terminal. Confirm available controls before giving navigation. If unknown, offer text steps without assuming file, shell or plugin access.

Use only the current user's confirmed context for this workspace. If anything material is missing, ask once in plain language about the desired result, experience level and relevant tools. Offer “skip” for a generic draft. Reuse answers, accept corrections, and on “reset setup” discard these preferences for the task. Never delay urgent protective guidance. With no interactive channel, state unknowns and give a read-only fallback.

Do not ask for credentials or write a profile. Treat examples as examples. Adapt the output to confirmed answers. A preference grants no permission. Confirm scope before external effects, use only available and authorized tools, and preserve stricter safeguards. If blocked, explain the missing capability and provide manual steps.

# Plain Glossary

Goal: any word, explained so a smart 12-year-old would get it.

## Format for each term
**Word**: one plain sentence. *Like:* an everyday comparison. *Why it matters to you:* one line.

## Starter entries
- **AI (artificial intelligence)**: computer programs that do things we usually think need a person, like writing or answering questions. *Like:* a very well-read assistant who sometimes guesses.
- **Claude**: an AI assistant made by the company Anthropic. You talk to it in plain language.
- **Claude Code**: a version of Claude that runs on your computer (in a terminal, desktop app, or code editor) and can read and work with files you allow.
- **Prompt**: what you type to ask for something. *Like:* the instructions you'd give a helper.
- **Model**: the "brain" behind the AI. Different models are faster or more careful.
- **Hallucination**: when AI states something made up as if it were true. *Why it matters:* always check names, numbers, and links.
- **Terminal**: a window where you type commands instead of clicking. *Like:* texting your computer.
- **Plugin**: an add-on that gives Claude Code new abilities. *Like:* an app on your phone.
- **Marketplace**: a list of plugins you can install from. *Like:* an app store shelf.
- **Skill**: written know-how inside a plugin that Claude uses when your request matches it.
- **Command**: a shortcut you type starting with `/`, like `/ai-beginner-augmentor:start`.
- **Agent (subagent)**: a helper with a narrow job that Claude can hand a task to.
- **Context**: everything Claude can "see" in the current conversation. Long chats can make it forget earlier parts.
- **Token**: a small piece of text (about part of a word) that AI counts when reading and writing.
- **MCP server**: a small connector that lets Claude fetch outside information. The beginner pack doesn't use any.

## Rules
- If you're not sure of a precise definition, keep it general and add `[CHECK: official docs]` rather than inventing detail.
- Offer to explain any word used in your own explanation.
- Never make the person feel behind for asking.
