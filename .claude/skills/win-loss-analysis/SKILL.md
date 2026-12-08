---
name: win-loss-analysis
description: Monthly win/loss analysis from CRM deals and call transcripts, with every reason backed by a quote. Use for "why do we lose deals", win/loss, loss reasons, or win rate against competitors.
---

# Win/loss analysis

Read `knowledge-core/governance.md` first.

## Triggers

Monthly before the win/loss review, or after a strategic deal closes (won or lost).

## Inputs

- CRM: closed deals in the period (stage, amount, segment, competitor field, loss reason, notes)
- Call transcripts for these deals (discovery, demo, negotiation)
- Interviews with buyers after the decision, where possible (20–30 minutes, ideally run by someone outside sales; guide: `icp-builder/references/buyer-interview.md`). Buyers tell an outsider what they don't tell the rep.
- `knowledge-core/01-icp-personas.md`, `02-positioning-messaging.md`, `03-competitors/`

## Steps

1. Segment the deals: won / lost / no decision; by competitor and segment. Treat "no decision" as its own outcome: the opponent there is the status quo, not a competitor.
2. Derive the real reasons for each deal from the transcripts. The CRM loss-reason field is often incomplete.
3. Back every reason with **at least one verbatim quote** (deal ID, call date). Label each reason as stated (what the buyer or the rep said) or revealed (what the buyer did: chose a competitor, stayed with the status quo, cut the scope, asked for a discount). Weight revealed reasons higher.
4. Group reasons into patterns: product gap, price and value, messaging and understanding, sales process, trust and references, timing.
5. Compare the patterns with the messaging architecture: where does a pillar not land? Where does a competitor argue better?
6. One recommendation per pattern, with an owner: PMM, sales, product, CS or RevOps.
7. Check the data: where the CRM loss reasons disagree with what buyers said, propose a sharper loss-reason list to RevOps.

## Quality rules

- No reason without a quote. Quotes short and verbatim.
- Pseudonymize customer-side people ("CFO, machinery, 800 employees").
- State the sample size; with fewer than ten deals, label results as a tendency.

## Output

`outputs/win-loss-analysis/YYYY-MM-win-loss.md`

```
## At a glance
period · deals won / lost / no decision · win rate overall and per main competitor

## The three most important patterns
1. [pattern] · affects x deals · evidence: "…" (deal ID, date)
   Recommendation: … · owner: …

## Per competitor
| Competitor | Won | Lost | Main reason | Evidence |

## Proposed changes
- Knowledge core: …
- Battlecards: …
- Product: …
- CRM loss reasons (RevOps): …
```

## Works with

- **Builds on:** the CRM, call transcripts, buyer interviews and `deal-coach` notes; also `adoption-expansion`, `business-case-narrative`.
- **Hands off to:** `battlecard-update`, `voice-of-customer` (product brief), `proof-harvest`, `icp-builder` (anti-ICP), `pricing-packaging`, `positioning-workshop` (quarterly refresh), RevOps (loss reasons).

## Approval

**Level 2:** PMM lead. Run the Compass first (quick check with `messaging-check`). Decisions are taken in the monthly win/loss review with sales and product.
