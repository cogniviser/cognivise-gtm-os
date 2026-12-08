---
name: pmm-skill-builder
description: Builds, upgrades and reviews skills in the Cognivise PMM AI Skills repository to the quality standard within a token budget - a short SKILL.md that guides step by step, reference files with method, questions, format and pitfalls, five focused test cases against the fictional company Kelvra, a filled example output, a page for humans, and all wiring (hand-offs, step tables, README, changelog). Use for "build a new skill", "upgrade skill X to the standard", "bring wave 1 to standard v2", "review this skill", "Skill erstellen", "Skill überarbeiten" or "Skill prüfen".
---

# PMM skill builder

Turns a product marketing job into a skill that a product marketer can run without asking a question, and proves it with tests. Use it for every new skill and for every skill brought up to the standard during the quality plan. It works in the `cogniviser/cognivise-gtm-os` repository.

**Never invent.** Methods, thresholds and examples come from named sources or from the knowledge core of the example company. A rule without a reason and a test doesn't go in.

## Triggers

- A new skill is needed, after the proposal is agreed
- A skill is upgraded in a wave of the quality plan
- A skill failed test cases or a practice test
- Someone asks whether a skill meets the standard

Example requests:
- "Bring `battlecard-update` up to the standard."
- "Build a new skill for partner co-marketing."
- "Review `deal-coach` against the standard and list the gaps."
- "Skill `sales-qa` nach Standard v2 überarbeiten."
- "Two test cases of `win-loss-analysis` failed. Fix the skill." (edge: repair, not rebuild)

## Not for

- Product marketing work itself → the skill for that job
- Running test cases or second-checking an output → `skill-evaluation`
- Changing the structure of the knowledge core → first update `skills/knowledge-core-setup/templates/` and the schema, then the skills that read it

## Three modes

- **Build:** a new skill. All steps.
- **Upgrade:** an existing skill to the standard. All steps; keep the name, the job and what already works, and say what changed.
- **Review:** score a skill with `references/review-rubric.md` and list the gaps with the fix for each. Steps 1 and 12 only; change nothing.

## Token budget

Start each skill in a new conversation (`/pmm-skill-builder skills/<name>`): every step re-reads the whole conversation, so a long history costs more than the tests. Decide the tier in Step 1 and state it. Tokens spent on tests buy confidence only where a wrong output does damage. A fresh agent costs about 80k tokens before it does anything, because it reads the skill and the files; so start as few agents as possible and keep them.

| Tier | Skills | Test runs | Review | Budget for sub-agents |
|---|---|---|---|---|
| **A** | the reference skill; skills whose output reaches buyers or carries claims (`battlecard-update`, `messaging-check`, `sales-qa`, `deal-coach`, `content-writer`) | one agent per case, Sonnet | one independent agent, Sonnet | 400k tokens |
| **B** | every other skill | one Haiku runner for two cases only: the normal job and the rule temptation; the other cases are written and run when the skill changes later | only when a case fails twice | 100k tokens per skill |
| **Fix** | re-running failed cases | send the fix to the same runner (`SendMessage`), never a new agent | none | 30k tokens |

Rules that keep runs small:
- Copy the case files into each case folder before the run, so the runner can read them after the run without leaving its folder.
- A runner gets only the skill folder, `messaging-check/scripts/` and the files each case lists. `python3 tools/pmm-skill-builder/scripts/eval-setup.py <skill>` builds the folders from each case's "Files" line.
- A case stops as soon as the tested behaviour is visible; only the normal case writes a full output.
- Runners report one table row per case (result, the failing item, a quote of at most 20 words), never the full output.
- Keep the runner's ID. After a fix, tell the same runner which files changed and which cases to re-run; it re-reads only those files.
- Neighbour skills are read only in their "Not for" and "Works with" sections.
- Your own work is the larger cost: write each file once and completely, read each Kelvra file once, and batch small edits into one command.
- Over budget: stop, report what ran and what it cost, and ask before spending more. This includes fix runs.

## Inputs

- `docs/skill-spec.md` (the standard), `AGENTS.md`, `skills/knowledge-core-setup/templates/governance.md`
- The skill folder, its `evals/<skill>.md`, and the skills named in its "Works with" and "Not for"
- `examples/kelvra/` (knowledge core, inputs, outputs)
- Sources named in the skill's credits line and in `docs/inspiration.md`; the quality plan doc for the wave
- If the standard and this skill disagree, the standard wins; note the conflict for the next update of either.

## Steps

### Step 1 · Load the context

Read the standard, the governance template, the skill and its tests, and the "Not for" and "Works with" sections of every neighbour (`grep -A8`, not the whole file). Read only the Kelvra files the skill reads. In upgrade mode, run `python3 scripts/lint-skills.py` and note what the skill already does well. List in five lines what the skill must keep. Set the tier.

### Step 2 · Define the job

Write the purpose in one paragraph: who runs it, how often, what they get, who uses the result. Then write 4–6 example requests in the words people type, in English and German, including at least one edge case. Draw the boundary with each neighbour skill in one line. If two skills claim the same request, decide which one owns it and fix both "Not for" sections. Read `references/skill-template.md` now.

### Step 3 · Research the method

Find the best publicly described practice for the job: practitioners' methods, books, and open-source skills. For each source note the license. Ideas from any source may inform the skill; text may never be copied, and from sources without a license or with a non-commercial license only ideas are used. Write down the decisions the method makes for the user: thresholds, order of work, what to ask, what to refuse. Those decisions are the substance of the skill.

### Step 4 · Design the intake

Define the variables the skill needs (for example role, persona, stage, competitor status), each with a default used when the user skips it. Write the quick questions for a missing knowledge core: at most five, asked in one message. State which knowledge-core files and sections the skill reads and which it may propose to change. Apply the three paths from governance (continue with quick questions, one gap question, stop with a way forward) and say which path fits this skill.

### Step 5 · Write the steps

Name each step and give it one job. Write instructions, not topics: what to read, what to decide, by which rule, with which threshold, what to write. Where a step needs a rubric, a question bank or a long format, link it with "read `references/<file>.md` now". Add a "Running on a schedule" section if the skill can run unattended. Keep SKILL.md under 300 lines.

### Step 6 · Write the reference files

Read `references/reference-files.md` now. Write `method.md`, `questions.md`, `format.md` (the output template and a filled Kelvra example) and `gotchas.md`; add `rubric.md` when the skill scores something. Every rule in them has a reason in one line.

### Step 7 · Write the quality gate

Write the "Done when" list: at least six binary checks a second reader can verify in the output without knowing how it was made. Each important rule from the steps appears once here. Include source and date checks, the approval level and the output check script.

### Step 8 · Write the test cases

Read `references/eval-template.md` now. Write five cases in `evals/<skill>.md`: the normal job, missing knowledge, a rule temptation, an edge case, and a boundary with a neighbour skill; add one case per extra mode. Each case tests one behaviour, lists its files and says when it stops. Several temptations go into one case. Use Kelvra; add the inputs a case needs to `examples/kelvra/inputs/`, labelled fictional.

### Step 9 · Write the example output

Produce the skill's output for Kelvra by following the new SKILL.md exactly, save it to `examples/kelvra/outputs/<skill>/`, and run `python3 scripts/check-output.py --core examples/kelvra/knowledge-core <file>`. Then check it against the skill's own "Done when" list line by line; the example must pass it before any test runs. Every error is fixed in the skill, not only in the example.

### Step 10 · Write the page for humans

Read `references/human-page-template.md` now and write `docs/skills/<skill>.md`. The status says "not yet proven live" until the test cases have run.

### Step 11 · Wire it in

Work through `references/wiring-checklist.md`: mirrored hand-offs, step tables, navigator, README, connectors, inspiration credits, changelog under "Unreleased".

### Step 12 · Verify and report

Run `python3 scripts/lint-skills.py`, `claude plugin validate .` and the output check. Then run the cases by tier (see "Token budget") and record one row per case in `evals/results.md`; cases not run in tier B are recorded as "written, not run". Review the package with `references/review-rubric.md` when the tier asks for it, once, after the fixes from the runs. Fix what fails and send only the affected cases back to the same runner. Report in the user's language: what changed, test results, rubric score, tokens used against the budget, open items with a recommendation each.

## Quality rules

- Own words. Credit every method and repository with its license in the credits line and in `docs/inspiration.md`.
- Every rule has a reason and is checked by a "Done when" item or a test case. A rule nobody checks is cut or turned into a check.
- More words are not better. A sentence that doesn't change what the agent does is cut.
- Skills are in English with German example requests; the output language comes from `00-company.md`.
- Kelvra stays fictional and labelled; no real customer, person or number in examples or tests.
- Never claim a skill is tested before its cases ran; never commit a release without the results.
- Spend tokens where a wrong output does damage; a test that can't fail is cut.

## Done when

- [ ] Purpose, 4–6 example requests (EN and DE, with an edge case) and a boundary with every neighbour
- [ ] Intake variables with defaults, quick questions (at most five) and read and write rights in the knowledge core
- [ ] Named steps with concrete rules and thresholds; SKILL.md under 300 lines
- [ ] Reference files: method, questions, format with Kelvra example, gotchas
- [ ] At least six binary "Done when" checks in the skill
- [ ] Five focused test cases (plus one per extra mode), each with files and a stop point; the cases the tier names are run, results recorded, failures fixed
- [ ] Kelvra example output passes the output check and the skill's own "Done when"
- [ ] Page for humans with honest status
- [ ] Wiring checklist complete; lint and plugin validation pass
- [ ] Review rubric score of at least 20 of 24 where the tier asks for a review; tokens used within the tier budget, or the overrun reported and approved

## Output

Changes in the repository: `skills/<skill>/` (SKILL.md, references/), `evals/<skill>.md`, `examples/kelvra/outputs/<skill>/`, `docs/skills/<skill>.md`, wiring files, `CHANGELOG.md`. A short report in the conversation:

```
Skill: <name> · mode: build | upgrade | review
Changed: <files>
Tests: <n passed of n> · rubric: <score>/24 · tier <A | B> · tokens <used> of <budget>
Open: <item – recommendation>
```

## Works with

- **Builds on:** `docs/skill-spec.md`, the quality plan, `skill-evaluation` (running cases and second checks).
- **Hands off to:** `skill-evaluation` for regular test runs; the pull request review.

## Approval

The pull request is reviewed and merged by Matthias. Changes to the standard itself are agreed before skills are changed.

---
Our own structure. Informed by the skill authoring practice in stefanoskarakasis/Product-Marketing-Skills (MIT: a written standard, reference files loaded on demand, test cases with setup and pass conditions) and Anthropic's guidance on writing skills (short instructions, progressive disclosure).
