# Rules for agents and contributors working on this repository

This file is for changing the skills. The working rules for using them in a company are in `CLAUDE.md` and `knowledge-core/governance.md`.

| If the task is | Read |
|---|---|
| Writing or changing a skill | `docs/skill-spec.md`, then the `tools/pmm-skill-builder` skill (modes Build, Upgrade, Review) |
| How the skills fit together | `docs/architecture.md`, the step table in `skills/knowledge-core-setup/templates/governance.md` |
| Knowledge-core files and templates | `skills/knowledge-core-setup/templates/` |
| Tools and connectors | `docs/connectors.md` |
| Testing a skill | `evals/README.md`, the `skill-evaluation` skill |
| Contributing | `CONTRIBUTING.md` |

## Layout

```
skills/                the skills, one folder each; the single source for every agent
.claude/skills  .agents/skills  .github/skills   links to skills/ for Claude Code, for Codex and Cursor, and for GitHub Copilot
.claude-plugin/        Claude Code plugin and marketplace manifests
.codex-plugin/ .agents/   Codex manifests
commands/              slash commands for the main jobs
hooks/                 the send guard
evals/                 test cases per skill and results
examples/kelvra/    a fictional company with a filled knowledge core
tools/                 skills for maintaining this library (pmm-skill-builder), not loaded by users
scripts/               lint-skills.py, check-output.py (shortcut)
docs/                  architecture, spec, connectors, rhythm, rollout, credits; docs/skills/ one page per skill for humans
```

## Checks before every commit

```
python3 scripts/lint-skills.py
claude plugin validate .
python3 scripts/check-output.py --core examples/kelvra/knowledge-core examples/kelvra/outputs/*/*.md
```

## Rules

- Change skills only in `skills/`. The folders `.claude/skills`, `.agents/skills` and `.github/skills` are links to it, so every agent reads the same files. On Windows, clone with `git config --global core.symlinks true` (and Developer Mode on), or copy `skills/` into the folder your agent reads.

- Every skill names its step, carries the "Never invent" line, a "Not for" and a "Done when" section, and mirrored hand-offs.
- One version everywhere: `CHANGELOG.md`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`.
- Name a skill or file only after checking that it exists.
- Credit methods and repositories with their license; never copy text from unlicensed or non-commercial sources.
