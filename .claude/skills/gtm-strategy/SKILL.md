---
name: gtm-strategy
description: Develops a go-to-market strategy for a product, segment or new market - the beachhead, the buying trigger, the motion chosen against deal economics (one primary, at most one secondary, a reason for every motion rejected), channels, market-entry readiness for a new region such as DACH, priorities, a 90-day plan and the metrics that show it works. Use for GTM strategy, go-to-market plan, market entry, entering DACH or a new country, choosing between sales-led, PLG or partners, or "how do we take this to market".
---

# GTM strategy

**Step 2 · Derive the foundations**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

A GTM strategy decides where to win first, how buyers will find and buy, and what the company stops doing. It sits between the diagnosis (`foundation-check`) and the execution (`launch-kit`, campaigns, ABM).

Prerequisite: drafts or versions of 00, 01, 02 and 07. Without an ICP and positioning, a GTM strategy is a budget guess.

Read `knowledge-core/governance.md` first.

## Triggers

- A new product, segment or region; entering DACH or leaving it
- Growth stalls although the product works; the motion feels wrong (outbound with low win rates, PLG without expansion)
- Annual planning, a funding round, a new CRO or CMO

## Not for

- The launch of one release → `launch-kit`
- Positioning itself → `positioning-workshop`
- Pricing and packages → `pricing-packaging` (this skill names the open price questions and hands them on)

## Inputs

- `00-company.md` (goals, where we play, budget, team), `01-icp-personas.md`, `02-positioning-messaging.md`, `07-market.md` (shifts, how buyers buy, regional specifics)
- CRM for 12–24 months: wins, losses and no-decisions by segment, source and motion; ACV and cycle length; expansion
- `foundation-check` report if it exists; `win-loss-analysis` outputs

## Steps

1. **Frame the decision.** One sentence: "We decide how to take [offer] to [segment or market] by [date]; success after 90 days is [metric]." Name what this strategy will not decide.
2. **Choose the beachhead.** The narrowest segment where we can win with references that persuade the next customers. Compare 2–4 candidates on: pain and trigger strength, our proof there, reachability, deal economics, competitive intensity, fit with "where we play". Pick one; say what the others need before they become targets.
3. **Name the trigger and the alternative.** What makes the beachhead buy now (from 07 and win/loss), and what do they do if they don't buy from us (usually the status quo)?
4. **Choose the motion against deal economics.** Score sales-led (field and inside), product-led, partner-led, marketing-led inbound, outbound and account-based, and community-led against ACV, cycle length, buying group size, how buyers research (07) and our current capacity. Without at least a rough ACV and cycle length, stop and ask; motion fit runs on economics, not preference. Choose one primary motion and at most one secondary; give a one-line reason for each motion you reject.
5. **Market-entry readiness (new region only).** For the region's buying specifics in 07: language and form of address, local references, data protection and hosting, procurement, works council, partners, local presence. Rate each ready / partly / missing and name what must exist before the first campaign.
6. **Channels and assets.** Per buying step (understand the problem, explore options, set requirements, choose, justify internally), the channel and the asset. Reuse what exists; list what must be built and by which skill.
7. **Priorities and what stops.** At most three priorities for the next 90 days, each with owner and budget range. Name what the company stops doing to make room.
8. **Risks and assumptions.** The three assumptions that would break the strategy if wrong, each with a cheap way to test it in the first 30 days.
9. **Metrics.** One outcome metric for 90 days and two or three leading indicators that move first (for example meetings in the beachhead, win rate against the status quo, time to first value). Baselines from the CRM with dates; targets set by the owner.

## Quality rules

- Every market statement from 07 or a dated source; every number from the CRM or marked `[OPEN]` with a recommendation.
- One beachhead, one primary motion. A strategy that targets everyone with every motion is a list, not a strategy.
- Options with trade-offs; leadership decides.
- Regulatory and legal statements per region are checked against primary sources and are not legal advice.

## Done when

- [ ] Decision sentence with the 90-day success metric
- [ ] Beachhead chosen from compared candidates, with the reason
- [ ] Motion scored on deal economics; one primary, at most one secondary, a reason for every rejection
- [ ] For a new region: readiness rated per specific, with what must exist first
- [ ] At most three priorities with owners, and what stops
- [ ] Three critical assumptions with a 30-day test each; metrics with baselines

## Output

`outputs/gtm-strategy/YYYY-MM-DD-<product-or-market>.md`

```
## The decision (and the 90-day success metric)
## Beachhead
| Candidate | Pain and trigger | Our proof | Reach | Deal economics | Competition | Choice |
## Trigger and the real alternative
## Motion
| Motion | Fit with ACV, cycle, buying group | Capacity | Decision and reason |
## Market-entry readiness (new region)
| Specific | Ready / partly / missing | What must exist first |
## Channels and assets per buying step
## Priorities for 90 days and what stops
## Assumptions and how we test them
## Metrics (outcome, leading indicators, baselines)
## Proposed changes to the knowledge core
```

## Works with

- **Builds on:** `foundation-check`, `icp-builder`, `positioning-workshop`, `market-landscape`, `win-loss-analysis`; also `founding-pmm-plan`.
- **Hands off to:** `launch-kit`, `abm-play`, `market-moment-campaign`, `partner-enablement`, `pricing-packaging`, `team-playbooks`, `pmm-impact-review` (the metrics).

## Approval

**Level 3:** leadership with the PMM lead and the head of sales. Run the Compass first (quick check with `messaging-check`).

---
Inspired by Geoffrey Moore's beachhead idea ("Crossing the Chasm") and the skills `go-to-market-strategy`, `gtm-motions` and `beachhead-segment` (stefanoskarakasis/Product-Marketing-Skills, MIT: motion choice against deal economics, a reason for every rejected motion) and `go-to-market` (pmalliance/product-marketing-skills, MIT). Our own structure and wording.
