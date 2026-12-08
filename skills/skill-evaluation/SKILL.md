---
name: skill-evaluation
description: Tests and improves the skills themselves - runs the written test cases in evals/ against the example company, re-checks a finished output against its own skill's "Done when" list before it goes out, records what each session taught in a learning log, and proposes concrete improvements to a skill. Use for testing a skill, skill evals, "did this output pass", a second check before sending, "what did we learn", or improving a skill.
---

# Skill evaluation

**Across all steps · Orientation**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Structure checks (`scripts/lint-skills.py`) and the output check (`messaging-check/scripts/check-output.py`) never run a skill. This skill tests what the skills actually produce, and turns what each session teaches into better skills.

## Triggers

- Before a skill is changed or released, and after every change
- An important output is about to leave the team (to leadership, customers, analysts)
- Monthly: read the learning log and propose improvements

## Not for

- Checking marketing copy against the messaging → `messaging-check`
- The structure of SKILL.md files → `scripts/lint-skills.py`

## Three modes

### A · Run the test cases

1. Use the example company in `examples/kelvra/`: copy its `knowledge-core/` into an empty test folder.
2. Take the cases for the skill from `evals/<skill>.md`. Each case has an input, the files it may use and pass conditions.
3. Run one case per fresh session. Compare the output with every pass condition. Record **pass**, **partial** (say what failed) or **fail** in `evals/results.md`, with date, model and skill version.
4. A failed case is a finding against the skill, not against the model: propose the change to the SKILL.md that would have prevented it.

### B · Second check of one output

5. Open the SKILL.md of the skill that produced the output. Re-apply its own "Done when" list and quality rules, one by one, without inventing new criteria. Then run the output check script.
6. Report each item as met, not met (with the place in the output) or not checkable. If the skill's own list is too weak to catch a real problem, that is a finding against the skill.

### C · Learn from sessions

7. After a session that taught something (a surprise, a wrong recommendation, missing context), ask three questions: What surprised you? What would you change in the result? What was missing? Write one specific, testable line into `outputs/skill-sessions.md`: date, skill, what happened, what to change.
8. Monthly, read the log. A lesson that appears two or more times becomes a proposed change to the skill or a new test case in `evals/`.

## Quality rules

- Judge against written pass conditions and the skill's own rules, never against taste.
- One case per fresh session; earlier cases must not leak into later ones.
- Changes to skills in an installation are proposals to the blueprint repository, not edits in place.

## Done when

- [ ] Mode A: every case run in a fresh session, results with date, model and version, a proposed fix per failure
- [ ] Mode B: every "Done when" item rated with the place in the output; script run
- [ ] Mode C: one testable line per session; recurring lessons turned into changes or test cases

## Output

- Mode A: `evals/results.md` (table) and proposed skill changes
- Mode B: the check in the conversation, or `outputs/skill-evaluation/YYYY-MM-DD-<output>.md` for level 2–3 outputs
- Mode C: `outputs/skill-sessions.md`

## Works with

- **Builds on:** every skill's "Done when" list; `pmm-navigator`.
- **Hands off to:** `knowledge-core-refresh` (when a failure comes from the knowledge core, not the skill); proposals to the blueprint repository.

## Approval

**Level 0** for running checks; changes to skills follow the repository's pull-request review.

---
Inspired by the evaluation practice in stefanoskarakasis/Product-Marketing-Skills (MIT: written cases with pass conditions against an example brain, a second check against the skill's own gate, a learning log) and the fictional worked examples in product-on-purpose/pm-skills (Apache-2.0). Our own structure and wording.
