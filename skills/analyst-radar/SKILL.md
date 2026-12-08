---
name: analyst-radar
description: Analyst radar for Gartner, Forrester, IDC, ISG or BARC - report calendar, readiness, competitor placements, analysts ranked by buyer influence and which sessions to hold, with a startup mode for a first analyst presence. Use for Magic Quadrant, Wave, Market Guide, analyst briefings, the Gartner calendar or analyst relations.
---

# Analyst radar

**Step 1 · Build the knowledge core**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Read `knowledge-core/governance.md` first.

## Triggers

Monthly; also 9, 6 and 3 months before a relevant report date; on request before a briefing.

## Not for

- Promoting a placement after a report → `market-moment-campaign` (check the firm's citation rules first)
- Preparing one briefing or inquiry → `analyst-briefing`; a Magic Quadrant, Wave or MarketScape → `analyst-evaluation`
- Competitor placements as part of a competitor analysis → `competitor-profile`

## Setup mode (for `knowledge-core-setup`)

If `06-analyst-landscape.md` is still empty: find relevant reports through the market category and competitors (press releases "named in …", the Gartner calendar, the list of Forrester Waves), record the analyst authors per report, check our own Peer Insights presence and suggest reference customers from `04-proof-library.md`. Result: a draft of 06 in `outputs/knowledge-core-setup/`.

## Startup mode

For a startup from seed to Series A without an analyst program: pick the one or two reports and the analysts that matter for its market, hand the first briefing to `analyst-briefing`, check eligibility for Gartner Peer Insights and the first reviews, and plan the next 90 days of analyst engagement. No paid contract is needed for a briefing.

## Inputs

- `knowledge-core/06-analyst-landscape.md`
- The public Gartner calendar for Magic Quadrants and Critical Capabilities (gartner.com/en/research/magic-quadrant)
- Public report announcements and competitors' press releases about placements
- `02-positioning-messaging.md`, `04-proof-library.md`, reference customers in 06, `07-market.md` (category and shifts)

## Steps

1. Check dates: which relevant reports are due in the next 12 months? Any changes since last month?
2. Collect competitor placements and how they communicate them (with sources).
3. Rate readiness: storyline in the market's language, proof, reference customers, Peer Insights reviews, recent briefings.
4. **Map the analysts by buyer influence.** For each relevant analyst: coverage, the reports they write, and evidence that our buyers actually use them (buyers naming a report in calls or win/loss, inquiries mentioned by champions, shortlists that mirror a report). Prioritise the two or three analysts who shape our buyers' decisions, not the most famous ones.
5. **Plan the next 90 days of contact** per prioritised analyst: briefing, inquiry, evaluation, nothing. Hand briefings to `analyst-briefing` and formal evaluations to `analyst-evaluation`.

## Quality rules

- Never promise or imply influence on evaluations.
- Dates always with source and date accessed; calendars change.
- A briefing is one-way: the vendor informs. Questions and feedback belong in an inquiry.
- Map every differentiator to the report's published evaluation criteria; a strength without a criterion doesn't count in the evaluation.

## Done when

- [ ] Every date with source and date accessed
- [ ] Readiness rated on five areas with evidence
- [ ] Analysts prioritised by evidence that buyers use them; next contact per analyst
- [ ] Follow-ups with owner and date; nothing that implies influence

## Output

`outputs/analyst-radar/YYYY-MM-analysts.md`

```
## Dates (next 12 months)
| Report | Date | Source / accessed | Status | Next step |
## Readiness (rating)
storyline · proof · references · Peer Insights · briefings
## Competitor placements
## Analyst map (by buyer influence)
| Analyst · firm | Coverage | Evidence buyers use them | Priority | Next contact |
## Recommendations for the next 30 days
## Proposed changes to 06-analyst-landscape.md
```

## Works with

- **Builds on:** 02, 04, 06 and 07; `competitive-radar` for placements; `customer-story` for references; also `competitor-profile`, `knowledge-core-setup`, `product-intake`, `proof-harvest`, `strategic-narrative`, `market-landscape`.
- **Hands off to:** the briefing; `market-moment-campaign` (report dates); `proof-harvest` (analyst mentions); `voice-of-customer` (analyst feedback for product); also `analyst-briefing`, `analyst-evaluation`.

## Approval

**Level 2; briefing materials level 3.** Run the Compass first (quick check with `messaging-check`). PMM lead; briefing materials also by leadership.

---
Inspired by the publicly described practice of analyst relations and the skill `analyst-relations-brief` (mohitagw15856/pm-claude-skills, MIT: demo and differentiators mapped to evaluation criteria, follow-ups with owners). Expressed in our own words; not affiliated with any analyst firm.
