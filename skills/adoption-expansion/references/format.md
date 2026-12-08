# Format: adoption-expansion

Internal language from `00-company.md` (without it, the language of the request); lines customers read are in the customer's language. Segment and churn review: under 900 words outside the tables. Value review: one page, under 300 words.

## Segment

```markdown
Skill: adoption-expansion · Date: YYYY-MM-DD · Status: Draft
Sources: <customer data with export date, knowledge-core files with dates>
Compass: <yes | no on question …>
Approval: Level 2 · <open | name, date>

# Adoption and expansion: <segment> · as of <date>
Mode: Segment. Data: <n customers, active, downgraded, churned>.
## Desired outcome
## Milestones
| Milestone | Observable state | Median days from go-live | n |
(stall thresholds: median × 1.5)
## Stalled customers by cause
| Customer | Stuck at | Days since go-live | Cause | Evidence | Owner |
## Usage without outcome
## Onboarding story and CS talk track
| Pillar [02] | Proves itself at | Talk track | Proof |
## Feature adoption plan
| Capability | Customers without it | Cause | Message | Channel | Measure |
## Expansion paths
| Path | Trigger | Evidence | Ready customers | Owner |
## Metrics
| Metric | Baseline | Target |
---
## Assumptions · Open questions · Proposed changes to the knowledge core
```

## Account: value review (one page for the champion)

```markdown
# Value review: <customer> · <period> · for <champion's role>
Not approved for use outside <customer>.

**Result:** <business result, before → after, customer's numbers>
**How we got there:** <arithmetic in one or two lines>
**Milestone reached:** <first value | full adoption | ready to expand>
**What's next:** <one adoption or expansion step, with the evidence>
**What it takes:** <from the customer> · <from us> · <date>
```

Then, for internal use: owned against possible (regions, teams, volume, products), whitespace with evidence, and the proposal to `proof-harvest` if the customer agrees.

## Churn review

```markdown
| Customer | Type | ARR before → after | CRM reason | CS note / usage | Cause | Avoidable |
(type: churn, downgrade, failed payment; failed payments listed apart, without a cause)

| Cause | n | ARR lost | Move |
```

## Examples (Kelvra, fictional)

Segment: `examples/kelvra/outputs/adoption-expansion/2026-12-08-all-customers.md`.

Value review for C-07, from `inputs/business-case-c-07.md`:

```markdown
# Value review: C-07 · 2026 · for the head of service
Not approved for use outside C-07.

**Result:** first-time fix from 68 % to 79 %; return visits for missing parts from 120 to 75 per month.
**How we got there:** 45 fewer return visits × €180 per visit (your controlling, 2025-11) = €8,100 per month, €97,200 per year.
**Milestone reached:** full adoption in Region Süd (2026-06-01).
**What's next:** Region Mitte, which already asks when it starts (QBR 2026-11-20).
**What it takes:** from you, a dispatcher for Mitte · from us, onboarding as in Süd · start date [OPEN: recommendation: agree in the January QBR].
```

Churn review excerpt, from `inputs/customer-health.csv`:

```markdown
| C-11 | churn | €52k → 0 | too expensive | parts planning never switched on | never activated | yes |
| C-09 | failed payment | €26k → 0 | payment failed | card expired | (finance) | – |
```
