---
name: rep-onboarding
description: Creates an onboarding plan for new sales or CS hires from the knowledge core - a four-week learning path, pitch exercises, role plays and a knowledge check. Use for onboarding, ramp-up or certifying new reps.
---

# Rep onboarding

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Read `knowledge-core/governance.md` first.

## Triggers

For every new person in sales or customer success; again as a refresher after every messaging refresh.

Ramp is graduated by evidence, not by elapsed time. A rep is ready when they can show it on calls, not when 30 days have passed.

## Not for

- Answering a rep's question during a deal → `sales-qa`
- The pitch itself → `sales-narrative`

## Inputs

- The full `knowledge-core/`
- Approved battlecards and launch kits
- Role and segment of the new person
- **The call library:** the best recorded calls per stage, one weak call with commentary, and the newest examples (note how old the newest one is)
- Last quarter's top loss reasons and objections from `win-loss-analysis`

## Steps

1. **Check findability first.** Can a rep find the pitch, the battlecards, the proof and the call library in under 30 seconds? Most unused material is unused because nobody finds it. Fix this before adding content: one place, one owner, an update rhythm.
2. A 30-day learning path by week: week 1 market, ICP and story; week 2 product and proof; week 3 competition and objections; week 4 deal practice. The call library is the curriculum: the new person listens to real calls and later has their own calls reviewed against them.
3. Per week: reading (files), one exercise (e.g. record a pitch to a CFO), five knowledge questions.
4. Role-play scenarios from real (pseudonymized) win/loss cases. The objections to drill are last quarter's top loss reasons, not the ones the product team would like to answer.
5. **Gates at 30, 60 and 90 days:**
   - **30 days, certified on the story:** runs the first-call pitch and discovery to standard, scored on real or role-play calls, not self-assessed.
   - **60 days, certified on the motion:** runs discovery on live calls with a manager or peer listening; first qualified opportunities.
   - **90 days, producing:** owns deals into mid-funnel; support steps down.
   Each gate has three outcomes: pass; targeted practice on a named gap with a retest date; or an honest early conversation. The most expensive outcome is learning at month nine what was visible at day 45.
6. Final check: elevator pitch, three objections, one competitive comparison.
7. **Certification rubric** for the manager: per element (story, discovery, proof, objections, competition) a score of 1–4 with what each level looks like. Certified from an average of 3 with no element below 2.
8. **Ramp metrics** agreed with the manager: time to first qualified meeting, to first proposal and to first closed deal, compared with the team median and with earlier hiring groups. Measure onboarding by these results, not by completed modules. Weekly one-to-one against the gate evidence; at least two call reviews per week until day 60.

## Quality rules

- Approved knowledge only; state the current version number of the knowledge core.
- Match exercises to the person's role and segment.

## Done when

- [ ] Findability checked; gaps fixed or named
- [ ] Learning path uses the call library and last quarter's loss reasons
- [ ] Gates at 30/60/90 days with evidence, rubric and the three outcomes
- [ ] Ramp metrics with the team median as comparison

## Output

`outputs/rep-onboarding/YYYY-MM-DD-<role>.md`

```
## Learning path (four weeks)
## Exercises and role plays
## Knowledge check with answers (separate section for the manager)
## Certification rubric
## Gates at 30 / 60 / 90 days
## Completion criteria and ramp metrics
```

## Works with

- **Builds on:** the knowledge core, `sales-narrative`, `battlecard-update`, `story-bank` and `win-loss-analysis` (role plays); also `launch-kit`, `strategic-narrative`, `team-playbooks`, `narrative-design`, `objection-library`.
- **Hands off to:** the manager (certification); questions from new reps go to the `sales-qa` gap list; also `pmm-impact-review`.

## Approval

**Level 1:** head of sales and PMM. Run the Compass first (quick check with `messaging-check`).

---
Inspired by the skills `sales-ramp-enablement` (swan-gtm/gtm-skills, MIT: gates by evidence, the call library as curriculum, measuring by results), `sales-enablement` (sidchaudhary/gtm-skills, MIT: findability first; LeadMagic/gtm-skills) and `sales-enablement` (coreyhaines31/marketingskills, MIT). Expressed in our own words; not affiliated.
