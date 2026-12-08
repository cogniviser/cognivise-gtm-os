---
name: rep-onboarding
description: Creates an onboarding plan for new sales or CS hires from the knowledge core - a four-week learning path, pitch exercises, role plays and a knowledge check. Use for onboarding, ramp-up or certifying new reps.
---

# Rep onboarding

Read `knowledge-core/governance.md` first.

## Triggers

For every new person in sales or customer success; again as a refresher after every messaging refresh.

## Inputs

- The full `knowledge-core/`
- Approved battlecards and launch kits
- Role and segment of the new person

## Steps

1. A 30-day learning path by week: week 1 market, ICP and story; week 2 product and proof; week 3 competition and objections; week 4 deal practice.
2. Per week: reading (files), one exercise (e.g. record a pitch to a CFO), five knowledge questions.
3. Role-play scenarios from real (pseudonymized) win/loss cases.
4. Final check: elevator pitch, three objections, one competitive comparison.
5. **Certification rubric** for the manager: per element (story, discovery, proof, objections, competition) a score of 1–4 with what each level looks like. Certified from an average of 3 with no element below 2.
6. **Ramp metrics** agreed with the manager: time to first qualified meeting, to first proposal and to first closed deal, compared with the team median.

## Quality rules

- Approved knowledge only; state the current version number of the knowledge core.
- Match exercises to the person's role and segment.

## Output

`outputs/rep-onboarding/YYYY-MM-DD-<role>.md`

```
## Learning path (four weeks)
## Exercises and role plays
## Knowledge check with answers (separate section for the manager)
## Certification rubric
## Completion criteria and ramp metrics
```

## Works with

- **Builds on:** the knowledge core, `sales-narrative`, `battlecard-update`, `story-bank` and `win-loss-analysis` (role plays); also `launch-kit`, `strategic-narrative`.
- **Hands off to:** the manager (certification); questions from new reps go to the `sales-qa` gap list.

## Approval

**Level 1:** head of sales and PMM. Run the Compass first (quick check with `messaging-check`).
