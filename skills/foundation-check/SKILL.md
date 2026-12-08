---
name: foundation-check
description: GTM Foundation Check before any major GTM investment - tests from the buyer's point of view whether positioning and customer value, target customers and buying triggers, and differentiation and proof hold up. Delivers a rating per area, a concrete insight, the five biggest gaps ranked by the growth metric they hold back, and a 90-day plan. Use for GTM readiness, a diagnosis before scaling, positioning due diligence, or "are we ready for more sales, marketing or AI".
---

# GTM Foundation Check

**Before step 1 · Diagnose**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Before a company puts more money into sales, campaigns or AI, this skill tests whether the foundation holds. It is the diagnosis before the build: what it finds, the builder skills fix afterwards. It works with or without a knowledge core.

It starts from the three questions buyers ask. Each one is a job for product marketing.

| The buyer asks | Product marketing's job | What is checked | Knowledge core | Builder skill for a gap |
|---|---|---|---|---|
| "What's in it for me?" | **Positioning and customer value** | Positioning, difference from every alternative including "do nothing", value in customer words | 02, 05 | `positioning-workshop`, `strategic-narrative`, `product-intake` |
| "Why should we act now?" | **Target customers and buying triggers** | ICP from the best customers, triggers, market shifts, buying group, buying decision | 01, 07 | `icp-builder`, `customer-research` |
| "Why should we choose you?" | **Differentiation and proof** | Proof and references, competition, analysts; plus materials (website, deck), sales (pitch, battlecards), processes (approval, rhythm) | 03, 04, 06 | `proof-harvest`, `competitor-profile`, `analyst-radar`, `messaging-check`, `sales-narrative` |

The order is binding: without clear value, no target group helps; without a target group, no proof convinces.

## Triggers

- Before an investment in sales, marketing, tools or AI (new reps, a campaign, a new segment or market)
- A new leader (CEO, CRO, CMO) needs a picture within 90 days
- Growth stalls, win rates drop, cycles get longer
- An existing PMM function needs a reset
- As the entry point to a client project, before `knowledge-core-setup`
- For investors: a portfolio company before a growth push

## Not for

- Building the knowledge core → `knowledge-core-setup` (this check sets its order)
- Reviewing a single asset → `messaging-check`

## Inputs

- Website, pitch deck, two or three current sales and marketing assets
- CRM export for 12 months (won, lost, no decision), if available
- 6–10 conversations over three weeks: leadership, sales (two), marketing, product, CS, 2–3 customers, 1–2 lost deals (guides: `company-voice-profile/references/strategy-interview.md`, `icp-builder/references/buyer-interview.md`)
- Existing files in `knowledge-core/`, if any

## Steps

1. **Narrative inventory** (as in `knowledge-core-setup`): per team, 3–5 verbatim examples of how they describe the company. The spread is already a finding for the first area.
2. **Answer the test questions per area** using the scorecard in [references/scorecard.md](references/scorecard.md). Answers: yes, partly, no; "not relevant" only where a criterion doesn't matter for the business model (e.g. analysts). Every answer needs evidence (conversation and date, CRM metric, asset). No evidence: at most "partly".
3. **Rate each area:**
   - **Solid:** in place, proven, used by every team
   - **Gaps:** exists, but unproven or inconsistent
   - **Missing:** absent, or every team says something different
4. **Check assets against the areas:** website, deck and one battlecard with `messaging-check` (full review). Contradictions are findings for the third area.
5. **Write the insight**, not just the rating: one or two sentences that connect the strength and the biggest gap and say what to do before the next investment. Example: "Your positioning is clear, but your sales team can't yet prove what sets you apart from competitors. Close this gap before you create more demand."
6. **Rank by business impact.** Each gap gets the growth metric it holds back: win rate, cycle length, deal size, pipeline quality (share of ICP), ramp time of new reps, or churn. For each gap, record today's value, the revenue or share of pipeline affected, and the expected effect as a range. Values come from the CRM or conversations only; if one is missing, write `[OPEN: …]` instead of estimating. Rank = revenue impact × urgency ÷ effort. At equal rank, a gap in the first or second area comes before the third. The top five go into the report.
7. **Decision:** "ready to scale", "build proof first" or "lay the foundation first", with three sentences of reasoning.
8. **90-day plan:** per gap, the builder skill, owner, date and metric.
9. **Results workshop** with the leadership team (90 minutes): insight, ratings, gaps, plan, decision.

## Quality rules

- No rating without evidence. "Solid" needs at least two independent sources.
- Rate criteria that don't matter for the business model as "not relevant" instead of distorting the result.
- Customer voices verbatim, short, without names. Always include lost deals.
- Describe competitors and alternatives fairly. Analysts: never promise or imply a placement.
- No solutions before the diagnosis: recommendations only in steps 7 and 8.
- Effects always as a range and with a source; no revenue promises. The assessment shows what a gap costs today, not what an offer guarantees.
- The system is assessed, never individual people.
- Data protection: conversations with consent, transcripts in approved systems only.

## Done when

- [ ] Every answer has evidence; "solid" has at least two independent sources
- [ ] The insight in one or two sentences connects the strength and the biggest gap
- [ ] Top five gaps with today's value, affected revenue and the effect as a range, or `[OPEN]` with a recommendation
- [ ] Decision in three sentences; 90-day plan with skill, owner, date and metric

## Output

`outputs/foundation-check/YYYY-MM-DD-<company>.md` with the standard header from `knowledge-core/governance.md`:

```
## Insight (1–2 sentences)
## Decision (3 sentences)
## Ratings
| Buyer question | Area | Rating | Reasoning | Evidence |
## Narrative inventory (gaps)
## The five biggest gaps
| # | Gap | Area | Metric held back | Today's value | Revenue affected | Expected effect (range) | Effort | Builder skill | Owner | Date |
## 90-day plan
## Proposed changes to the knowledge core
## Open questions
```

Plus a one-page version for the leadership team.

## Works with

- **Builds on:** whatever exists in the knowledge core; conversations, CRM and assets otherwise; `messaging-check` for the asset review; also `market-landscape`.
- **Hands off to:** `knowledge-core-setup` and the builder skill named for each gap in the 90-day plan; also `pmm-navigator`, `founding-pmm-plan`, `gtm-strategy`.

## Approval

**Level 2** (a finding for leadership); any knowledge core changes that follow are level 3. Run the Compass first (quick check with `messaging-check`). PMM lead; results workshop with leadership.

---
Inspired by April Dunford's publicly described order of positioning components, Adele Revella's "5 Rings of Buying Insight" (Buyer Persona Institute) and the "proof before claims" idea in `product-marketing` (coreyhaines31/marketingskills, MIT). Our own structure and wording. Not affiliated with the people named.
