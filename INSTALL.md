# Install the Cognivise PMM AI Skills

These are installation steps for an AI agent (Claude, Codex, Cursor, Copilot or any agent that reads Agent Skills). A person only needs one prompt:

```text
Install the Cognivise PMM AI Skills: https://github.com/cogniviser/cognivise-gtm-os/blob/main/INSTALL.md
```

---

## For the agent: how to install

Tell the person in one sentence what you are about to do, then work through the steps. Ask only where a step says so.

### 1. Find out where you are running

- **Claude Code, Codex, Cursor, Copilot or any session with a terminal and a project folder:** follow step 2.
- **Claude on the web, desktop or mobile without a project folder:** follow step 3.

### 2. Install into the project folder

1. Download the repository to a temporary folder:
   `git clone --depth 1 https://github.com/cogniviser/cognivise-gtm-os.git <temp-folder>`
   If `git` is missing, download `https://github.com/cogniviser/cognivise-gtm-os/archive/refs/heads/main.zip` and unzip it instead.
2. Copy every folder from `<temp-folder>/skills/` into the skills folder your agent reads in the project: `.claude/skills/` for Claude Code, `.agents/skills/` for Codex and Cursor, `.github/skills/` for GitHub Copilot. If several agents are used in the project, copy into `skills/` once and ask whether to link the agent folders to it. Create the folder if it doesn't exist. If a skill with the same name already exists, list those skills and ask once whether to overwrite them all, skip them all or decide one by one.
3. Copy `<temp-folder>/knowledge-core/README.md` to `./knowledge-core/README.md` and `<temp-folder>/outputs/README.md` to `./outputs/README.md`, unless they already exist.
4. Add the working rules: for Claude Code, if the project has no `CLAUDE.md`, copy `<temp-folder>/CLAUDE.md`; for other agents, add the same rules as a section in `AGENTS.md`. If the file exists, don't change it. Instead, offer to add the block that the `knowledge-core-setup` skill describes.
5. Delete the temporary folder.
6. Go to step 4.

The skills load the next time the agent starts in this folder. In the current session, read a skill's `SKILL.md` directly if the person wants to use it right away.

### 3. Install in Claude on the web, desktop or mobile

1. Download the repository as described in step 2.1.
2. Package each skill as a zip file whose top-level folder has the skill's name, for example `foundation-check.zip` containing `foundation-check/SKILL.md`.
3. If you can save skills for the person here (for example with a skill proposal card), offer that for the skills they want. Otherwise send the zip files and explain how to add them: **Customize → Skills → Upload a skill**, one file per skill.
4. Recommend a Claude Project for the knowledge core. Its files are the shared memory that every skill reads.
5. Go to step 4.

### 4. Confirm and get started

Finish with a short message:

- how many skills were installed, and where;
- three good first prompts:
  1. "Run a GTM Foundation Check for <company>."
  2. "Set up our knowledge core."
  3. "Prepare my meeting with <account>."
- that the `knowledge-core-setup` skill creates the knowledge core whenever they are ready.

Don't start the knowledge core setup unless the person asks.

## Updating

When the person asks to update the skills, download the repository again as in step 2.1. Compare each skill folder with the installed one and list what changed. Ask before overwriting a skill the person has edited. Never touch `knowledge-core/` or `outputs/` during an update.
