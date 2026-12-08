# Skill standard

Every skill in this repository meets this standard. `scripts/lint-skills.py` checks the mechanical parts; `skill-evaluation` and the test cases in `evals/` check the rest.

**The test:** could a product marketer who has never seen this skill follow it step by step, in every edge case, without asking? If not, it isn't done.

## Folder

```
.claude/skills/<skill-name>/
├── SKILL.md          required; the instructions, short enough to read in full
├── references/       optional; methods, rubrics, long tables, read only when a step says so
├── templates/        optional; output templates (never a file named SKILL.md)
└── scripts/          optional; helpers that must also work without them
evals/<skill-name>.md test cases for the skill (at least three)
```

- `SKILL.md` stays under 300 lines and about 2,500 words. Rubrics, long examples and question banks go to `references/`, and the step that needs them says "read `references/x.md` now".
- The folder name equals `name` in the frontmatter.

## Frontmatter

```yaml
---
name: skill-name
description: What it produces, in one or two sentences, then "Use for" with the phrases people actually say.
---
```

The description decides when the skill loads. Keep it under 1,024 characters (aim for 600), lead with the result, and include the words a user would type ("battlecard", "Magic Quadrant", "Wettbewerb" if German users are expected).

## Sections, in this order

| Section | What it holds |
|---|---|
| `# Title` | the skill name in words |
| Step line | `**Step 1 · Build the knowledge core**`, `**Step 2 · Derive the foundations**`, `**Step 3 · Use it every day**`, `**Learn · Feeding results back**`, `**Before step 1 · Diagnose**` or `**Across all steps · Orientation**` |
| Never invent | `**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it [OPEN] or ask.` |
| Purpose | one short paragraph: what it does and why; someone reading it knows whether this is the right skill |
| `## Triggers` | when it runs: events and rhythms |
| `## Not for` | what it doesn't do, each with the skill to use instead |
| Modes (optional) | `## Two modes` or `## Three modes` when a skill does distinct jobs |
| `## Inputs` | knowledge-core files it reads, data from tools by category (`~~CRM`), what it does when something is missing (the three paths in governance) |
| `## Steps` | numbered, one job per step, concrete enough to follow; a step that needs a reference file says so |
| `## Running on a schedule` | only for scheduled skills: when it acts, the quiet run, what it remembers, when it stops |
| `## Quality rules` | the rules that apply throughout; say each rule once |
| `## Done when` | four to eight binary checks a second reader can verify in the output |
| `## Output` | file path and the output structure in a code fence |
| `## Works with` | `Builds on:` and `Hands off to:`; every link appears on both sides |
| `## Approval` | the level from governance and who approves |
| Credits | a line after `---`: methods and repositories that inspired it, with licenses |

## Writing

- Instructions to the agent, in plain English: verbs, short sentences, one thought per sentence.
- Concrete over clever: give the threshold, the number, the example.
- Name another skill or file only after checking it exists.
- No promises the knowledge core can't support; no vendor names where a category will do.

## Test cases

`evals/<skill-name>.md` holds at least three cases: the normal case, a case with missing knowledge, and a case that tempts the skill to break a rule (an unsourced claim, a stale price, an unapproved customer name). Each case has an input, the files it may use, what the output must include, what it must not include, and one pass condition. Cases use the fictional company in `examples/kelvra/`.

## Changes

- Changes to skills go through a pull request with the CHANGELOG updated under "Unreleased".
- New skill or changed behaviour: minor version. Fix or docs only: patch. Breaking change to the knowledge-core structure: major.
- Run `python3 scripts/lint-skills.py` and `claude plugin validate .` before opening the pull request.
