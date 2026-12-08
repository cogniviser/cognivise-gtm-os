# Changelog

## 1.2.0 · 2026-12-08

- Codex support: the same skills install as a Codex plugin (`.codex-plugin/`, `.agents/plugins/`).
- Plugin manifest `.claude-plugin/plugin.json` with icon, so `claude --plugin-dir` works for a one-session trial.
- README: start with a task, Codex install, troubleshooting.

## 1.1.0 · 2026-12-08

- One-prompt install: `INSTALL.md` holds the steps Claude follows, for Claude Code and for the Claude app. The same prompt updates the skills later.

## 1.0.0 · 2026-12-07

- First public release in English.
- 30 skills in eight categories, including the new `pricing-packaging` and `adoption-expansion`.
- Knowledge core templates and governance moved into `knowledge-core-setup/templates/`, so the skills work as a plugin, from a prompt install or as a template repository.
- Output language is set per company in `00-company.md`.
- Claude Code plugin marketplace (`/plugin install pmm-skills@cognivise`).
- Apache 2.0 license.
