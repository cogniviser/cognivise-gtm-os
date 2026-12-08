---
name: deal-coach
description: Prepares or debriefs a specific deal - the story for each member of the buying group, objections, competitors and next steps - based on the CRM, calls and the knowledge core. Use for deal prep, objection handling or "how do we win account X".
---

# Deal coach

Read `knowledge-core/governance.md` first.

## Triggers

On request from a rep, before an important meeting or after a call.

## Inputs

- The deal in the CRM (stage, amount, contacts and roles, competitor, notes)
- Transcripts of previous calls
- Public information on the account, with dates: annual report or funding, leadership changes, job ads, press, regulation that affects them
- `01-icp-personas.md`, `02-positioning-messaging.md`, `03-competitors/`, `04-proof-library.md`, the current battlecard
- `07-market.md` (regional buying specifics, e.g. procurement, works council, data protection)

## Steps

1. Summarize the deal: trigger, pain in the customer's words, decision process, buying group, risks.
   Add what changed at the account recently (public sources with dates) and what it means for this deal. Label interpretations as hypotheses.
2. For each role in the buying group: what is their main goal, which pillar and which proof fit?
3. Objections raised and to be expected, with answer and proof.
4. The competitive situation, with a pointer to the battlecard.
5. Check where the buying group stands in its buying jobs: problem identification, solution exploration, requirements building, supplier selection, validation, consensus creation. Name the job the next meeting has to move forward.
6. Name the "no decision" risk: is the cost of the status quo clear to the person who signs? If not, suggest `business-case-narrative`.
7. Next steps with dates (a mutual plan if the deal is late stage) and three discovery questions for the next meeting.

## Quality rules

- Customer-facing statements use proof with status "approved" only.
- No roadmap promises that `05-product-roadmap.md` doesn't allow.
- Name the gaps in the deal clearly (missing economic buyer, unclear process).

## Output

`outputs/deal-coach/YYYY-MM-DD-<account>.md` (internal only)

```
## The situation in five sentences
## Buying group
| Role | Goal | Pillar | Proof | Status in the deal |
## Objections and answers
## Competition
## Where the buying group stands
## Risks and gaps
## Next steps and discovery questions
```

## Works with

- **Builds on:** 01, 02, 04, 07, the current battlecard, `story-bank` and `sales-narrative`; also `abm-play`, `battlecard-update`, `icp-builder`, `pricing-packaging`, `product-intake`, `proof-harvest`.
- **Hands off to:** `business-case-narrative` (no-decision risk), `proof-harvest` (reference calls), `win-loss-analysis` after the deal closes.

## Approval

**Level 0.** Run the Compass first (quick check with `messaging-check`). No formal approval (internal, deal-specific); the head of sales may spot-check.
