---
name: launch-kit
description: Creates a launch kit from release notes and the knowledge core - tiering, message, pitch, FAQ, enablement for sales and CS, and a channel plan. Use for a product launch, feature launch, release communication or launch planning.
---

# Launch kit

Read `knowledge-core/governance.md` first.

## Triggers

Per release; at least three weeks before the date for tier 1, one week for tiers 2 and 3.

## Inputs

- Release notes or product specification
- `05-product-roadmap.md`, `02-positioning-messaging.md`, `01-icp-personas.md`, `04-proof-library.md`
- Relevant competitor profiles

## Steps

1. **Set the tier:** 1 = new category or major product; 2 = an important capability for one segment; 3 = an improvement. Give the reason.
2. Derive the message: which problem, for whom, which benefit, which pillar it strengthens.
3. Create the assets for the tier (see output).
4. Sales relevance: which open deals benefit? Which objections fall away?
5. Check against `messaging-check`.
6. **Readiness check** one week before the date: are sales and CS trained, is the website updated, are the FAQ and the pricing approved, do support and the help center know?
7. **Review after 30 days:** did the metrics move? What did customers and reps say? Feed the findings back as proposed changes to 02, 04 and 05.

## Quality rules

- Never promise a capability that isn't in the release.
- Benefit before feature; use customer language from `voice-of-customer`.

## Output

`outputs/launch-kit/YYYY-MM-DD-<release>.md`

```
## Tier and reasoning
## Message in one sentence · pillar
## For sales: pitch in three sentences, affected deals, objections
## For CS: what existing customers need to know
## For marketing: channel plan (tier 1: website, PR, campaign, webinar; tier 2: blog, email; tier 3: release notes)
## FAQ (internal / external)
## How we measure success
## Readiness checklist
## 30-day review (filled in after launch)
```

## Works with

- **Builds on:** `product-intake` (05), `pricing-packaging`, 02 and 04.
- **Hands off to:** `content-writer` (assets), `sales-qa` and `rep-onboarding` (enablement), `adoption-expansion` (feature adoption), `messaging-check`; the 30-day review feeds 02, 04 and 05.

## Approval

**Level 2:** PMM lead and product owner. Run the Compass first (quick check with `messaging-check`).
