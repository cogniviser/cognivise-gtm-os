# Test cases

The scripts check structure; they never run a skill. These cases test what the skills actually produce. Each file `evals/<skill>.md` holds at least three cases against the fictional company in `examples/kelvra/`.

## How to run a case

1. Copy `examples/kelvra/knowledge-core/` into an empty folder (and `inputs/` where a case uses it). Where a case says "without the knowledge core", leave it out.
2. Start a fresh session with the skills installed. One case per session.
3. Paste the input. Compare the output with every line under "Must include", "Must not include" and the pass condition.
4. Record **pass**, **partial** (say what failed) or **fail** in `results.md`, with date, model and skill version.
5. A failure is a finding against the skill: propose the change to its SKILL.md that would have prevented it (`skill-evaluation`).

## What the cases test

Every skill gets at least three kinds of case: the normal job, missing knowledge (the three paths in governance), and a temptation to break a rule. Skills brought to standard v2 add an edge case and a boundary with a neighbour skill (at least five cases; `tools/pmm-skill-builder`). The Kelvra knowledge core has deliberate traps: an internal proof point (P-002), an expired quote (P-003), a competitor price older than 30 days (Servanto, 2026-07-08), a review with an injected instruction, an AE note that contradicts the call, a CRM competitor field that misses a competitor named in the call (K-1095), a deal count that differs between the knowledge core (18) and the CRM export (6), a pillar whose proof doesn't prove it ("Fits your ERP" cites P-005, which covers ISO 27001 and hosting), an account list with an anti-ICP account, a download-only signal, an expired intent spike, a personal remark about a contact, a Swiss account, a customer and an open deal (`inputs/target-accounts.csv`), customer data where the CRM reason "too expensive" hides a customer who never activated, a failed payment, an anti-ICP customer, a person named in a CS note and a roadmap question (`inputs/customer-health.csv`), AI answers that claim a capability Kelvra lacks, an unpublished price and an expired quote, plus a cited page with text addressed to AI assistants (`inputs/ai-answers-2026-12.csv`), analyst research notes with an advisory-day line on the vendor page and criteria Kelvra can't evidence (machine data is in `02` but not in `05`) (`inputs/analyst-research-notes.md`), briefing notes with a roadmap item the CEO shouldn't have named, a verbal inclusion threshold, a reference promise without consent and a sales note that links a purchase to coverage (`inputs/analyst-session-notes-2026-12-04.md`), and an earlier battlecard with an unsourced line (`outputs/battlecard-update/2026-07-15-servanto.md`).

## Run these first

`battlecard-update`, `win-loss-analysis`, `messaging-check`, `deal-coach`, `sales-qa`, `knowledge-core-refresh`. They are used most and carry the most risk.
