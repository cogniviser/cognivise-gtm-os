# Contributing

Improvements from practitioners make these skills better. Every contribution is credited in the skill and in `docs/inspiration.md`.

## What helps most

1. **A test case that fails.** Add it to `evals/<skill>.md` with input, expected output and pass condition. A failing case is the clearest description of a problem.
2. **A sharper step.** A threshold, a question, a check you use in real work that the skill is missing.
3. **A new skill** for a job the library doesn't cover. Open a proposal issue first, so we can agree on the step and the boundaries with existing skills.

## How

1. Read `docs/skill-spec.md`. With an agent, use `tools/pmm-skill-builder`: it builds or upgrades a skill step by step and reviews it against the rubric in `tools/pmm-skill-builder/references/review-rubric.md`.
2. Branch: `skill/<name>`, `fix/<name>` or `docs/<topic>`.
3. Change the skill, add or update its test cases, and add a line under "Unreleased" in `CHANGELOG.md`.
4. Run `python3 scripts/lint-skills.py` and `claude plugin validate .`.
5. Open a pull request: what changed, why, and which test case shows it.

## Rules

- Write in your own words. If you adapt a method or another repository, name it with its license in the skill's credits line. We don't take text from repositories without a license or with a non-commercial license.
- No customer data, names or credentials in skills, examples or tests. Examples use the fictional company in `examples/kelvra/`.
- Skills in an installation are not changed in place; improvements come back here as proposals.
