---
name: proof-harvest
description: Collects and maintains proof for 04-proof-library.md - metrics, quotes, references, certifications and analyst mentions - with approval status and expiry date, including the approval request to the customer. Use for proof points, references, case studies, customer quotes or evidence for claims.
---

# Harvest proof

Read `knowledge-core/governance.md` first.

## Triggers

- Building the knowledge core
- A pillar or persona has no approved proof
- Monthly: new candidates from `voice-of-customer`, `win-loss-analysis` and CS; expiring proof

## Inputs

- Case studies, customer logos and testimonials on the website
- Public reviews, analyst mentions, certifications
- The synthesis from `customer-research` (proof candidates), CRM (reference readiness), CS (success numbers)
- Template: `knowledge-core/04-proof-library.md`

## Steps

1. **Collect candidates** and type them: metric, quote, reference, logo, analyst, certification.
2. **Map them:** every piece of proof supports at least one messaging pillar and one persona. Make the gaps per pillar visible.
3. **Set the status:**
   - `approved`: written consent from the customer, or published by the customer
   - `internal`: internal use and confidential analyst briefings only
   - `requested`: approval in progress
4. **Set an expiry date** (default 24 months; metrics 12 months).
5. **Draft the approval request** for important candidates (see below).

## Approval request template (short, to the customer contact)

> Subject: Quick approval for a quote
> In our conversation on [date] you said: "[quote]". May we use this with [name/role, company | anonymous: industry, size] on our website and in presentations? We're happy to adjust the wording.

## Quality rules

- Metrics only with base and period ("cycle time −30% over 6 months, one customer"). No extrapolation.
- No names without approval.
- Mark expired proof; don't delete it.

## Output

Draft in `outputs/knowledge-core-setup/YYYY-MM-DD-04-proof.md`:

```
| ID | Type | Statement | Customer | Pillar | Source | Status | Valid until |
## Gaps per pillar
## Open approval requests
```

## Approval

**Level 3:** PMM lead. File customer approvals where they can be found. Run the Compass first (quick check with `messaging-check`).
