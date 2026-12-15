# Augmentor Packs in a graphical interface (GUI)

Choose a pack under plugins, open one skills folder and read its SKILL.md. Paste the exercise into chat with a sample task. Ask for one coaching question. The copied exercise has no live tools or delegated agents.

## Claude.ai and Claude Duet (ZIP upload, no terminal)

Claude Duet inherits custom skills uploaded to your Claude account. To install any of the 99 non-developer coaching skills without a terminal:

1. Build (or download from Releases) the standalone skill ZIPs via `python3 scripts/build_web_zips.py` (outputs to `dist/web-skills/`, including the 4-skill starter set in `dist/web-skills/claude-duet-starter/`: `first-week-tour.zip`, `question-coach.zip`, `answer-checking.zip`, and `privacy-basics.zip`).
2. In Claude on the web, open **Settings > Capabilities** and turn on **Create and edit files** (Code execution).
3. Open **Customize > Skills**, click **+ Add > Upload skill**, and select the `.zip` file.
4. Toggle the skill on. Claude and Claude Duet will load it automatically when your request matches.

Start with 3 to 5 skills rather than uploading an entire pack at once so you keep Pro usage limits and auto-triggering predictable.

## Web browser

Use the open chat or workspace. A browser on a phone is still the web interface. If import is unavailable, use text. Keep private data out of shared chats.

## Desktop app

Check the selected workspace and any visible import or connector controls. Use only explicitly selected files. Confirm the runtime and permissions before relying on local integrations.

## Mobile app or tablet

Choose one task and give a short, redacted example. Ask for tap-by-tap guidance. If a required control is absent, continue in text or hand off the task and remaining checks to a supported environment. Do not assume anything synced.

## IDE or editor panel

Check which project is open and whether the editor is attached to a local folder, WSL, a container or a remote workspace. Use the [CLI guide](CLI.md) only when you have a terminal in the intended environment.

## Where work runs

Five optional stdio add-ons (`tools-domain-checks`, `tools-github-releases`, `tools-holidays-nager`, `tools-package-health`, and `tools-sec-edgar`) require a local host that can launch Node.js 18+ and reach their public data sources. They do not run inside Claude.ai or Claude Duet without being re-hosted as remote HTTPS MCP connectors. Without them, supply the data yourself or leave live facts unverified.

These are manual usage paths. Native app availability, file imports and account permissions require a check in the specific client.
