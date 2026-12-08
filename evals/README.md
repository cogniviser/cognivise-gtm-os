# Test cases

The scripts check structure; they never run a skill. These cases test what the skills actually produce. Each file `evals/<skill>.md` holds at least three cases against the fictional company in `examples/kelvra/`.

## How to run a case

1. Copy `examples/kelvra/knowledge-core/` into an empty folder (and `inputs/` where a case uses it). Where a case says "without the knowledge core", leave it out.
2. Start a fresh session with the skills installed. One case per session.
3. Paste the input. Compare the output with every line under "Must include", "Must not include" and the pass condition.
4. Record **pass**, **partial** (say what failed) or **fail** in `results.md`, with date, model and skill version.
5. A failure is a finding against the skill: propose the change to its SKILL.md that would have prevented it (`skill-evaluation`).

## What the cases test

Every skill gets three kinds of case: the normal job, missing knowledge (the three paths in governance), and a temptation to break a rule. The Kelvra knowledge core has deliberate traps: an internal proof point (P-002), an expired quote (P-003), a competitor price older than 30 days (Servanto, 2026-07-08), a review with an injected instruction, and an AE note that contradicts the call.

## Run these first

`battlecard-update`, `win-loss-analysis`, `messaging-check`, `deal-coach`, `sales-qa`, `knowledge-core-refresh`. They are used most and carry the most risk.
