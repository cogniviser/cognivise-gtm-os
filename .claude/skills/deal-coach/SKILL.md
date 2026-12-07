---
name: deal-coach
description: Prepares or debriefs a specific deal - the story for each member of the buying group, objections, competitors and next steps - based on the CRM, calls and the knowledge core. Use for deal prep, objection handling or "how do we win account X".
---

# Deal coach

Read `knowledge-core/governance.md` first.

## Trigger

On request from a rep, before an important meeting or after a call.

## Inputs

- The deal in the CRM (stage, amount, contacts and roles, competitor, notes)
- Transcripts of previous calls
- `01-icp-personas.md`, `02-positioning-messaging.md`, `03-competitors/`, `04-proof-library.md`, the current battlecard

## Steps

1. Summarize the deal: trigger, pain in the customer's words, decision process, buying group, risks.
2. For each role in the buying group: what is their main goal, which pillar and which proof fit?
3. Objections raised and to be expected, with answer and proof.
4. The competitive situation, with a pointer to the battlecard.
5. Next steps and three discovery questions for the next meeting.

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
## Risks and gaps
## Next steps and discovery questions
```

## Approval

**Level 0.** Run the Compass first (quick check with `messaging-check`). No formal approval (internal, deal-specific); the head of sales may spot-check.
