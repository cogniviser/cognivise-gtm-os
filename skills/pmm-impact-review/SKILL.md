---
name: pmm-impact-review
description: Shows what product marketing contributes to the business - a scorecard with one outcome metric, the inputs that move it and 8-16 metrics across win rate, pipeline quality, adoption, enablement and analyst relations, with baselines, trends and honest attribution (contributed, not caused). Use for PMM metrics, PMM impact, a quarterly business review of product marketing, OKRs for PMM, "is our product marketing working", or analyst relations impact.
---

# PMM impact review

**Learn · Feeding results back**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Product marketing rarely closes a deal alone, so its impact is easy to overclaim or to miss. This review measures what PMM work changed, with baselines and honest attribution.

Read `knowledge-core/governance.md` first.

## Triggers

- Quarterly, before planning; or 90 days after `gtm-strategy`, a tier 1 launch or a repositioning
- Leadership asks what product marketing delivers
- Setting PMM goals or OKRs for the next period

## Not for

- Whether one launch is working → `launch-kit` (30/90/180-day reviews)
- Why deals are won or lost → `win-loss-analysis`
- Rating individual people → never; the review rates the system

## Inputs

- Goals from `00-company.md`; the metrics set in `gtm-strategy` and `launch-kit`
- CRM: win rate by segment and against the main alternatives, no-decision rate, cycle length, ACV, pipeline share in the ICP, source
- Usage of assets (enablement tool, CRM attachments, page views), `messaging-check` pass rates, `rep-onboarding` ramp times
- Adoption and retention data; analyst relations activity from `analyst-radar` and `analyst-briefing`
- `ai-visibility-audit` results, if any

## Steps

1. **One outcome metric.** The result product marketing should move this period, taken from 00 (for example win rate against the status quo in the beachhead). Check it: does it reflect customer value and revenue, can PMM influence it, is there a baseline?
2. **Three to five input metrics** that move it and that PMM work touches directly: share of deals using the current pitch, objections answered before the proposal, time to first qualified meeting for new reps, assets used per deal.
3. **The scorecard, 8–16 metrics in five areas,** 2–4 each:
   - **Win and pipeline:** win rate against the main alternatives, no-decision rate, pipeline share in the ICP, cycle length
   - **Adoption and expansion:** time to first value, adoption of launched capabilities, net revenue retention where PMM ran a play
   - **Enablement:** ramp time, pitch certification, asset findability and use, `sales-qa` gaps closed
   - **Message quality:** `messaging-check` first-time pass rate, consistency across surfaces, how AI answer engines describe us
   - **Analyst relations:** briefings held, coverage in relevant reports, analyst mentions in deals (buyers who name an analyst report), inquiries answered
   Each with baseline (source, date), current value, trend, target (set by the owner) and update rhythm.
4. **Attribution, honestly.** For each change, say what PMM did, what else changed in the same period (new reps, pricing, market) and how strong the link is: **direct** (a controlled comparison, for example deals with and without the new pitch), **plausible** (timing and mechanism fit) or **unclear**. Never claim a cause the data can't support.
5. **Cut vanity metrics.** Drop metrics that only count activity (assets produced, posts published) unless they lead to an outcome metric. A scorecard nobody updates every two weeks is too big.
6. **Three decisions for next period:** what to do more of, what to stop, what to test. Each with the evidence.

## Quality rules

- Every value from a named source with a date; targets come from the owner, not from this skill.
- Small samples are labelled: below five cases it's a signal, not a trend.
- Present what didn't work as plainly as what did.

## Done when

- [ ] One outcome metric with a baseline; three to five input metrics
- [ ] 8–16 metrics in five areas, each with source, date, baseline, trend and owner
- [ ] Attribution rated direct / plausible / unclear for every claimed effect
- [ ] Vanity metrics removed; three decisions with evidence

## Output

`outputs/pmm-impact-review/YYYY-QN-impact.md`

```
## Outcome metric and the three decisions (one paragraph for leadership)
## Input metrics
## Scorecard
| Area | Metric | Baseline (source, date) | Now | Trend | Target | Owner | Rhythm |
## What PMM did and what changed
| Change | PMM work | Other factors | Attribution (direct / plausible / unclear) |
## What didn't work
## Proposed changes to the knowledge core (00 goals)
```

## Works with

- **Builds on:** `gtm-strategy`, `launch-kit`, `win-loss-analysis`, `rep-onboarding`, `messaging-check`, `analyst-briefing`, `ai-visibility-audit`, `adoption-expansion`; also `analyst-evaluation`, `partner-enablement`.
- **Hands off to:** leadership and planning; `founding-pmm-plan` (next period's priorities), `knowledge-core-refresh`.

## Approval

**Level 2:** PMM lead; shared with leadership. Run the Compass first (quick check with `messaging-check`).

---
Inspired by the skill `pmm-metrics` (stefanoskarakasis/Product-Marketing-Skills, MIT: one outcome metric, a few inputs, a small scorecard, no vanity metrics) and the launch metrics ideas in `launch-metrics` (deanpeters/Product-Manager-Skills, ideas only). Our own structure and wording.
