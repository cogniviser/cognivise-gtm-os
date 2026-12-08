---
name: analyst-radar
description: Analyst radar and briefing preparation for Gartner, Forrester, IDC, ISG or BARC - report calendar, readiness, competitor placements and a briefing storyline, with a startup mode for a first analyst presence. Use for Magic Quadrant, Wave, Market Guide, analyst briefings, the Gartner calendar or analyst relations.
---

# Analyst radar

Read `knowledge-core/governance.md` first.

## Triggers

Monthly; also 9, 6 and 3 months before a relevant report date; on request before a briefing.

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
4. For a briefing request: a 45-minute storyline structured as market context → our view of the market → buyers → differentiation with proof → vision → traction. Leave time for questions.

## Quality rules

- Never promise or imply influence on evaluations.
- Dates always with source and date accessed; calendars change.
- A briefing is one-way: the vendor informs. Questions and feedback belong in an inquiry.

## Output

`outputs/analyst-radar/YYYY-MM-analysts.md`

```
## Dates (next 12 months)
| Report | Date | Source / accessed | Status | Next step |
## Readiness (rating)
storyline · proof · references · Peer Insights · briefings
## Competitor placements
## Recommendations for the next 30 days
## Proposed changes to 06-analyst-landscape.md
```

## Approval

**Level 2; briefing materials level 3.** Run the Compass first (quick check with `messaging-check`). PMM lead; briefing materials also by leadership.
