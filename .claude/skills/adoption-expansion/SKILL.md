---
name: adoption-expansion
description: Helps product marketing drive adoption and expansion in the customer base - the customer's desired outcome per segment, value milestones, the story that carries the sales promise into onboarding, feature adoption campaigns, expansion paths backed by evidence, and value reviews the champion can take to leadership. Use for adoption, onboarding messaging, feature adoption, expansion, upsell, cross-sell, the renewal story, QBRs or value reviews, or "why don't customers use X".
---

# Adoption and expansion

Recurring revenue follows recurring value. Customers renew and expand when they reach the outcome they bought for, in a way that suits them. Product marketing makes sure the promise made in sales carries into onboarding, adoption and the next purchase.

Read `knowledge-core/governance.md` first.

## Triggers

- Low usage of key capabilities, or a launch nobody adopts
- Renewals at risk, flat net revenue retention
- Planning expansion targets or a cross-sell motion
- CS asks for a value review or QBR template

## Inputs

- `00-company.md` (land and expand pattern, retention metrics), `01-icp-personas.md` (segments, buying group, success for each role), `02-positioning-messaging.md` (the promise), `04-proof-library.md`, `05-product-roadmap.md`
- Business cases and sales handoff notes from won deals
- Product usage data, CS notes, support tickets, NPS, churn and downgrade reasons
- CRM: products owned, expansion and contraction history, renewal dates

## Steps

1. **Define the desired outcome per segment.** It has two parts: the **required outcome** (the business result they bought for, from the business case and handoff notes) and the **appropriate experience** (how they want to get there: self-serve, guided, with a partner). Check both in 3–5 customer conversations.
2. **Set value milestones.** First value, full adoption, ready to expand. For each: what the customer has achieved, how it shows in data or CS notes, typical time after go-live.
3. **Find where customers stall.** Use usage data, tickets and CS notes. Sort every stall into one of three causes: they don't know (a messaging and enablement problem: product marketing), they can't (an onboarding problem: CS), or it isn't valuable to them (a product or fit problem: product, and a check of the ICP).
4. **Carry the promise into onboarding.** Map each sales pillar from 02 to the first value milestone. Write the CS talk track and the onboarding messages per milestone, in the customer's language and in the form of their appropriate experience.
5. **Drive feature adoption.** For launched capabilities (see `launch-kit`): which segments does the capability serve, which job does it get done for them, which message and channel reach the actual users? Measure adoption, not announcements.
6. **Build the value review.** A one-page template the champion can take to their own leadership: the outcome against the baseline from the business case, what's next, and what it takes. Only the customer's own numbers.
7. **Map expansion paths.** From the data: what do customers add next, and what triggers it (milestone reached, a new team or region, a new regulation)? For each path: the evidence from comparable customers (proof IDs), the story, and who owns it (CS or AE). For a single account, list owned vs. possible across products, teams, regions and volume, and record something as whitespace only if there is at least one piece of evidence.
8. **Close the loop.** Churn and downgrade reasons get the same treatment as `win-loss-analysis`: verbatim, sourced, grouped into patterns. Findings go to product and, as proposed changes, to the anti-ICP in 01.
9. **Measure.** Time to first value, adoption of key capabilities, gross and net revenue retention, expansion pipeline, references won.

## Quality rules

- No expansion pitch before the customer has reached value. Successful customers expand; unsuccessful ones churn.
- Whitespace only with evidence. "They could buy everything" is not a finding.
- Recommend only what serves the customer's outcome, never a feature for its own sake.
- Usage and CS data are personal data where they name people: aggregate or pseudonymize in outputs.
- Customer numbers in value reviews belong to the customer; share them externally only with approval.

## Output

`outputs/adoption-expansion/YYYY-MM-DD-<segment-or-account>.md`

```
## Desired outcome per segment (required outcome + appropriate experience)
## Value milestones
| Milestone | What the customer achieved | Observable in | Typical time |
## Where customers stall (don't know / can't / not valuable)
## Onboarding story and CS talk track
## Feature adoption plan
## Value review template
## Expansion paths
| Path | Trigger | Evidence (proof IDs) | Story | Owner |
## Metrics
## Proposed changes to the knowledge core (01 anti-ICP, 05 milestones and expansion paths)
```

## Works with

- **Builds on:** `business-case-narrative` (the promised outcome), `launch-kit`, 02, 04 and 05; also `pricing-packaging`, `voice-of-customer`.
- **Hands off to:** `customer-story` and `proof-harvest` (results), `win-loss-analysis` (churn reasons), `icp-builder` (anti-ICP), `pricing-packaging` (expansion paths).

## Approval

**Level 2** for campaigns and templates; changes to 01 and 05 are level 3. Run the Compass first (quick check with `messaging-check`). PMM lead and head of customer success.

---
Inspired by Winning by Design's publicly described Bowtie model and Customer Success Operating Model (recurring revenue as the result of recurring impact); Lincoln Murphy's "Desired Outcome" (required outcome plus appropriate experience); the skills `expansion-whitespace` (anthropics/knowledge-work-plugins, Apache-2.0) for owned vs. possible with evidence, and `onboarding` and `churn-prevention` (coreyhaines31/marketingskills, MIT) for time to value and risk signals. Our own wording. Not affiliated with the people or organizations named.
