# Augmentor Packs in a graphical interface (GUI)

New to Claude or redeeming a Claude Duet pass? Start with the plain-English [Claude Duet 7-Day Starter Runbook](https://krosebrook.github.io/duet.html) for the Day-1 onboarding interview prompt and 1-click skill downloads.

## Claude.ai and Claude Duet (1-click ZIP upload, no terminal)

Claude Duet automatically inherits custom skills uploaded to your Claude account. Start with 3 to 5 skills so Pro usage limits and auto-triggering stay predictable:

1. Download any ready-to-upload starter `.zip` below (do not unzip it):
   - Beginner starter set: [first-week-tour.zip](https://krosebrook.github.io/downloads/first-week-tour.zip), [question-coach.zip](https://krosebrook.github.io/downloads/question-coach.zip), [answer-checking.zip](https://krosebrook.github.io/downloads/answer-checking.zip), [privacy-basics.zip](https://krosebrook.github.io/downloads/privacy-basics.zip)
   - Everyday work and life: [email-triage-and-reply.zip](https://krosebrook.github.io/downloads/email-triage-and-reply.zip), [meeting-prep-and-actions.zip](https://krosebrook.github.io/downloads/meeting-prep-and-actions.zip), [intake-grill.zip](https://krosebrook.github.io/downloads/intake-grill.zip), [doctor-visit-prep.zip](https://krosebrook.github.io/downloads/doctor-visit-prep.zip), [interview-prep.zip](https://krosebrook.github.io/downloads/interview-prep.zip)
2. In Claude on the web, open `Settings > Capabilities` and turn on `Create and edit files` (Code execution).
3. Open `Customize > Skills`, click `+ Add > Upload skill`, and select the `.zip` file.
4. Toggle the skill on. Claude and Claude Duet will load it automatically when your request matches.

## Manual copy-paste (any AI chat)

If you prefer not to upload a file, open any pack under `plugins/`, open a skill's `SKILL.md`, and paste the workflow into chat alongside your task. Keep private data out of shared chats.

## Developers and maintainers (building all 100 ZIPs locally)

To package all 100 non-developer skills across all 13 non-technical packs locally, run `python3 scripts/build_web_zips.py` (outputs to `dist/web-skills/`).

## Where work runs

Five optional add-ons (`tools-domain-checks`, `tools-github-releases`, `tools-holidays-nager`, `tools-package-health`, and `tools-sec-edgar`) are developer tools that require a local machine with Node.js 18+. They do not run inside Claude.ai or Claude Duet. Skip them if you do not code.
