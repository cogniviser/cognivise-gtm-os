---
name: voice-of-customer
description: Monthly synthesis of the customer's voice from calls, support tickets, NPS and reviews - what customers value, what bothers them and the words they use compared with our messaging. Use for customer feedback, voice of the customer, VoC, or what customers like or criticize about us.
---

# Voice of the customer

Read `knowledge-core/governance.md` first.

## Trigger

Monthly, or before a messaging refresh, a launch or roadmap planning.

## Inputs

- Call transcripts with existing customers (onboarding, QBR, renewal)
- Support tickets and NPS comments (export)
- Public reviews (G2, Gartner Peer Insights) from the last 90 days
- `knowledge-core/01-icp-personas.md`, `02-positioning-messaging.md`

## Steps

1. Collect statements and cluster them by theme: value experienced, problems, wishes, reasons to switch, language used.
2. For each cluster: frequency, segment, typical customer wording (verbatim).
3. Compare with the messaging architecture: do customers say what we say? Which words do they use that we don't?
4. Mark new proof candidates for `04-proof-library.md` (with the note "request approval from the customer").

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
## Proposed changes to the knowledge core
```

## Approval

**Level 2:** PMM lead. Run the Compass first (quick check with `messaging-check`). Product receives the "problems" and "wishes" themes.
