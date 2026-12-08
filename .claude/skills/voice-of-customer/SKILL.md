---
name: voice-of-customer
description: Monthly synthesis of the customer's voice from calls, support tickets, NPS, reviews, lost deals and analyst feedback - what customers value, what bothers them, the words they use compared with our messaging, and a brief the product team can act on. Use for customer feedback, voice of the customer, VoC, what customers like or criticize, or bringing the market into product decisions.
---

# Voice of the customer

Read `knowledge-core/governance.md` first.

## Triggers

Monthly, or before a messaging refresh, a launch or roadmap planning.

## Inputs

- Call transcripts with existing customers (onboarding, QBR, renewal)
- Support tickets and NPS comments (export)
- Public reviews (G2, Gartner Peer Insights) from the last 90 days
- The latest `win-loss-analysis` output (product-related loss reasons) and notes from analyst inquiries or briefings in `06-analyst-landscape.md`
- `05-product-roadmap.md` (what is already planned)
- `knowledge-core/01-icp-personas.md`, `02-positioning-messaging.md`

## Steps

1. Collect statements and cluster them by theme: value experienced, problems, wishes, reasons to switch, language used.
2. For each cluster: frequency, segment, typical customer wording (verbatim).
3. Compare with the messaging architecture: do customers say what we say? Which words do they use that we don't?
4. Mark new proof candidates for `04-proof-library.md` (with the note "request approval from the customer").
5. **Write the product brief.** Translate the themes into problems, not feature requests: which job customers can't get done, for which segment, how often, how much revenue is affected (open pipeline lost, renewals at risk), and what the evidence is (verbatim quote, deal ID, ticket, analyst note). Mark what the roadmap in 05 already covers. Rank the problems by revenue affected and frequency.

## Quality rules

- Verbatim quotes with source; no customer-side names.
- Show praise and criticism in balance.

## Output

`outputs/voice-of-customer/YYYY-MM-voc.md`

```
## What customers value (in their words)
## What bothers them
## Wishes, with frequency
## Customer language vs. our messaging
| Customers say | We say | Recommendation |
## Proof candidates
## For the product team
| Problem (customer's words) | Segment | Frequency | Revenue affected | Evidence | On the roadmap? |
## Proposed changes to the knowledge core
```

## Approval

**Level 2:** PMM lead. Run the Compass first (quick check with `messaging-check`). The product brief goes to the product lead and is discussed in the monthly roadmap or win/loss review.
