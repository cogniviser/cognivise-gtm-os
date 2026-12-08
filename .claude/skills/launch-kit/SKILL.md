---
name: launch-kit
description: Creates a launch kit from release notes and the knowledge core - a tier scored on six criteria, the message, readiness by function with owners and dates, go/no-go criteria, pitch, FAQ, enablement for sales and CS, a channel plan and paired leading and lagging metrics with 30/90/180-day reviews. Use for a product launch, feature launch, release communication, launch planning or "is this launch working".
---

# Launch kit

**Step 2 · Derive the foundations**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

A launch succeeds when customers adopt the new capability and sales can sell it. A launch day with noise and no adoption is not a success.

Read `knowledge-core/governance.md` first.

## Triggers

Per release; at least six weeks before the date for tier 1, three weeks for tier 2, one week for tier 3. Again at 30, 90 and 180 days for the review.

## Not for

- Writing the individual assets → `content-writer` (this skill defines what is needed)
- Packaging and price of the new capability → `pricing-packaging` first
- Driving usage in the customer base after launch → `adoption-expansion`

## Inputs

- Release notes or product specification; is it reversible (feature flag)?
- `05-product-roadmap.md`, `02-positioning-messaging.md`, `01-icp-personas.md`, `04-proof-library.md`
- Relevant competitor profiles; open deals and the objections that block them

## Steps

1. **Score the tier.** Rate six criteria low / medium / high, each with a one-line reason:
   - revenue at stake
   - new for customers
   - new for us (new channel, model or process)
   - legal, security or compliance exposure
   - effect on what customers already use (replaces, competes with or must coexist with it)
   - partner or channel impact

   **Tier 2 is the default.** Recommend a tier and say why in one line. If the team goes lighter, name what drops out. If scores split (low revenue, high compliance exposure), say so: a tier 2 launch can carry a tier 1 compliance workload. Watch for tier inflation (everything is tier 1) and deflation (a big change labelled tier 3 to avoid work).
2. **Check the scope.** Is it simple, valuable and complete for one use case? If not, cut the scope to the part that is, and launch that.
3. **Derive the message:** which problem, for whom, which benefit, which pillar it strengthens. Benefit before feature, in customer words from `voice-of-customer`.
4. **Sales relevance:** which open deals benefit? Which objections fall away? Which do-not-say lines apply (not yet available, roadmap)?
5. **Readiness by function.** One row per deliverable with an owner (a person, not "the team"), a date and a status. Sales and partners are briefed before customers hear. Support is trained before the first customer uses it. Pricing is in the quote tool. Security and legal reviews are done.
6. **Write go/no-go criteria before the gate,** not after the status is known. Gate one week out for tier 1 and 2, and a final call the day before. If readiness lags behind the tier, flag the gap. Don't downgrade the tier quietly.
7. **Define success before launch.** Pair every lagging indicator with a leading one that moves first. Cover four areas: adoption, revenue, delivery and support, customer. Add guardrails that must not break, such as discount depth or incident rate: volume bought with discounts is not success. Every target has a baseline with a source, a date and an owner who agreed it. The team sets the numbers; this skill only flags targets far above past results.
8. **Check the assets** with `messaging-check`.
9. **Plan the next 30 days:** momentum content (customer proof, comparison, round-up email) and a second wave on the founder's or expert's channel. A launch that goes silent after day one loses most of its effect.
10. **Review at 30, 90 and 180 days:** 30 days asks whether the launch is running (fix execution). 90 days asks whether customers adopt it. 180 days asks whether it pays off. Feed the findings back as proposed changes to 02, 04 and 05.

## Quality rules

- Never promise a capability that isn't in the release. Roadmap items follow the rules in 05.
- Judge adoption on activation (accounts that reached the first useful result), not on purchases or sign-ups.
- Thresholds and responses are agreed before anyone sees results.

## Done when

- [ ] Tier with six scores and a one-line reason; what drops out if lighter
- [ ] Every readiness row has a named owner, a date and a status
- [ ] Go/no-go criteria written and dated before the gate
- [ ] Each lagging metric has a leading partner; baselines with source; at least one guardrail
- [ ] Message checked with `messaging-check`; no claim without proof ID or `[OPEN]` with a recommendation
- [ ] Dates for the 30/90/180-day reviews in the calendar

## Output

`outputs/launch-kit/YYYY-MM-DD-<release>.md`

```
## Tier: scores, reasoning, what a lighter tier would drop
## Message in one sentence · pillar
## For sales: pitch in three sentences, affected deals, objections, do-not-say
## For CS: what existing customers need to know, and when
## For marketing: channel plan by tier (tier 1: website, PR, campaign, webinar; tier 2: blog, email; tier 3: release notes) and the 30-day plan
## FAQ (internal / external)
## Readiness by function
| Deliverable | Function | Owner | Date | Status |
## Go/no-go criteria and dates
## Success metrics
| Area | Leading indicator | Lagging indicator | Baseline (source) | Target | Owner |
Guardrails:
## Reviews at 30 / 90 / 180 days (filled in after launch)
```

## Works with

- **Builds on:** `product-intake` (05), `pricing-packaging`, 02 and 04; also `competitor-profile`, `voice-of-customer`, `gtm-strategy`.
- **Hands off to:** `content-writer` (assets), `sales-qa` and `rep-onboarding` (enablement), `adoption-expansion` (feature adoption), `thought-leadership` (the second wave), `messaging-check`; the reviews feed 02, 04 and 05; also `knowledge-core-refresh`, `team-playbooks`, `pmm-impact-review`.

## Approval

**Level 2:** PMM lead and product owner. Level 3 for tier 1 launches, new pricing or regulatory topics. Run the Compass first (quick check with `messaging-check`).

---
Inspired by the publicly described launch-tiering practice in product marketing; ideas from `launch-plan` and `launch-metrics` (deanpeters/Product-Manager-Skills: tier dial, readiness by function, leading and lagging pairs, reviews at 30/90/180 days), `launch-tiering-framework` (mohitagw15856/pm-claude-skills, MIT), `launch` (coreyhaines31/marketingskills, MIT: scope gate) and `launch-strategy` (alirezarezvani/claude-skills, MIT: post-launch momentum). Expressed in our own words; not affiliated.
