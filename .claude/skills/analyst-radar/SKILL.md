---
name: analyst-radar
description: Analyst radar and briefing preparation for Gartner, Forrester, IDC, ISG or BARC - report calendar, readiness, competitor placements and a briefing storyline, with a startup mode for a first analyst presence. Use for Magic Quadrant, Wave, Market Guide, analyst briefings, the Gartner calendar or analyst relations.
---

# Analyst radar

**Step 1 · Build the knowledge core**

Read `knowledge-core/governance.md` first.

## Triggers

Monthly; also 9, 6 and 3 months before a relevant report date; on request before a briefing.

## Not for

- Promoting a placement after a report → `market-moment-campaign` (check the firm's citation rules first)
- Competitor placements as part of a competitor analysis → `competitor-profile`

## Setup mode (for `knowledge-core-setup`)

If `06-analyst-landscape.md` is still empty: find relevant reports through the market category and competitors (press releases "named in …", the Gartner calendar, the list of Forrester Waves), record the analyst authors per report, check our own Peer Insights presence and suggest reference customers from `04-proof-library.md`. Result: a draft of 06 in `outputs/knowledge-core-setup/`.

## Startup mode

For a startup from seed to Series A without an analyst program: pick the one or two reports and the analysts that matter for its market, prepare the first briefing storyline, check eligibility for Gartner Peer Insights and the first reviews, and plan the next 90 days of analyst engagement. No paid contract is needed for a briefing.

## Inputs

- `knowledge-core/06-analyst-landscape.md`
- The public Gartner calendar for Magic Quadrants and Critical Capabilities (gartner.com/en/research/magic-quadrant)
- Public report announcements and competitors' press releases about placements
- `02-positioning-messaging.md`, `04-proof-library.md`, reference customers in 06, `07-market.md` (category and shifts)

## Steps

1. Check dates: which relevant reports are due in the next 12 months? Any changes since last month?
2. Collect competitor placements and how they communicate them (with sources).
3. Rate readiness: storyline in the market's language, proof, reference customers, Peer Insights reviews, recent briefings.
4. For a briefing request, build a briefing kit:
   - **Objective and the one message** the analyst should remember.
   - **Storyline for 45 minutes,** in the analyst's taxonomy: market context → our view of the market → buyers → differentiation with proof → vision → traction. Leave a third of the time for questions.
   - **Demo mapped to the evaluation criteria** of the report in play, one moment per criterion.
   - **Hard questions with honest answers:** pricing, scale, gaps, competitors, churn. Concede limits; analysts check.
   - **Roadmap rules:** what may be named, what only under NDA (per 05).
   - **Follow-up:** what we send, by when, who owns the relationship; log the briefing and any feedback in 06.

## Quality rules

- Never promise or imply influence on evaluations.
- Dates always with source and date accessed; calendars change.
- A briefing is one-way: the vendor informs. Questions and feedback belong in an inquiry.
- Map every differentiator to the report's published evaluation criteria; a strength without a criterion doesn't count in the evaluation.

## Done when

- [ ] Every date with source and date accessed
- [ ] Readiness rated on five areas with evidence
- [ ] Briefing kit: one message, storyline, demo per criterion, hard questions with honest answers
- [ ] Follow-ups with owner and date; nothing that implies influence

## Output

`outputs/analyst-radar/YYYY-MM-analysts.md`

```
## Dates (next 12 months)
| Report | Date | Source / accessed | Status | Next step |
## Readiness (rating)
storyline · proof · references · Peer Insights · briefings
## Competitor placements
## Briefing kit (when a briefing is planned)
## Recommendations for the next 30 days
## Proposed changes to 06-analyst-landscape.md
```

## Works with

- **Builds on:** 02, 04, 06 and 07; `competitive-radar` for placements; `customer-story` for references; also `competitor-profile`, `knowledge-core-setup`, `product-intake`, `proof-harvest`, `strategic-narrative`, `market-landscape`.
- **Hands off to:** the briefing; `market-moment-campaign` (report dates); `proof-harvest` (analyst mentions); `voice-of-customer` (analyst feedback for product).

## Approval

**Level 2; briefing materials level 3.** Run the Compass first (quick check with `messaging-check`). PMM lead; briefing materials also by leadership.

---
Inspired by the publicly described practice of analyst relations and the skill `analyst-relations-brief` (mohitagw15856/pm-claude-skills, MIT: demo and differentiators mapped to evaluation criteria, follow-ups with owners). Expressed in our own words; not affiliated with any analyst firm.
