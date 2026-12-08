---
name: pricing-packaging
description: Prepares pricing and packaging decisions for B2B software from the product marketing seat - diagnosis from deal data, a value metric, packages built on willingness to pay (leader, filler, killer), price positioning against the alternatives, discount guardrails and the price story for sales. Use for pricing, packaging, tiers, value metric, willingness to pay, a price increase, discounting or price objections.
---

# Pricing and packaging

Price is part of positioning. It tells buyers what the product is worth and whom it is for. Product marketing prepares the decision with evidence; leadership makes it.

Read `knowledge-core/governance.md` first.

## Triggers

- Discounts get deeper, or "too expensive" shows up in lost deals
- A launch, a new segment or a new edition needs packaging
- A planned price increase or a new pricing model

## Three modes

- **Diagnose and fix:** existing pricing leaks value (deep discounts, "too expensive" losses, flat expansion).
- **New product or package:** a launch, a new segment, a new edition.
- **Price change:** an increase or a new model that existing customers will feel.

## Inputs

- `00-company.md` (pricing logic, discount range, decision rights), `01-icp-personas.md` (segments, who owns the budget), `02-positioning-messaging.md` (value, alternatives), `04-proof-library.md` (results), `05-product-roadmap.md` (capabilities, current packages)
- CRM for 12–24 months: list vs. net price, discount by segment and rep, win rate by discount band, deal size distribution, loss reason "price", expansion revenue
- Call transcripts where price came up; win/loss outputs
- Competitor pricing from `03-competitors/`, public sources only, with dates

## Steps

1. **Diagnose where price hurts.** Discount depth and spread by segment, deals escalated to the deal desk, "price" as a loss reason. Check the transcripts: "too expensive" often means "value not understood". Classify each finding as a pricing problem or a value problem.
2. **Choose the value metric.** The unit the customer pays for should grow with the value they get. Score 3–5 candidates (per user, per site, per volume, per outcome) on four questions: Does the buyer understand it? Does it grow with value? Can the buyer budget for it? Can we measure it?
3. **Research willingness to pay.** Talk about value and price early, in 10–20 conversations per segment: what result is worth how much, which price range feels acceptable, expensive, too expensive. Use the guide below. Triangulate with deal data. Treat the results as indications, not as a price list.
4. **Segment by needs and willingness to pay**, not by firmographics alone. Start from the segments in 01 and check whether they really value different things.
5. **Build the packages.** Per segment, sort capabilities into **leaders** (most customers value them and would pay for them), **fillers** (nice to have) and **killers** (valued by a few, unwanted by many; they kill a deal when forced into a bundle). Leaders define a package, fillers round it off, killers become add-ons. Three or four packages at most, plus enterprise. Name the fence that moves a customer up.
6. **Position the price.** The reference is the next-best alternative, including the cost of the status quo. Place the price against competitors with dated sources. Check that the price signal matches the positioning (premium, value, entry).
7. **Set guardrails and enable sales.** List price, discount bands and who approves beyond them, and give-gets (a discount only in exchange for term, volume, a reference or a case study). Write the price story for sales: value before price, and answers with proof to the three most common price objections. Hand complex deals to `business-case-narrative`.
8. **Plan a price change** (only in that mode): who is affected, grandfathering, notice periods, the message per segment, a talk track for CS and sales, how to measure churn and downgrades.
9. **Test before rollout.** One segment, region or new-customer cohort first. Measure win rate, discount depth, ACV, cycle length and, for existing customers, NRR.

## Willingness-to-pay conversation (part of a buyer interview)

- What result would make this investment clearly worth it for you? How would you measure it?
- What do you spend today on solving this, including people's time?
- Which of these capabilities would you miss most if they disappeared? Which wouldn't you pay for?
- At what price would this feel like a bargain? Expensive but worth considering? Too expensive to consider? (Ask for ranges, not a single number.)
- Who would have to approve a purchase at that level?

## Quality rules

- Product marketing recommends, leadership decides. State options with trade-offs, not a single answer.
- Never invent willingness to pay. Mark sample size and segment on every finding.
- Ranges instead of points; label assumptions.
- Competitor prices only from public sources with date. Never discuss prices with competitors.
- No prices, discounts or packages leave the company before approval.

## Output

`outputs/pricing-packaging/YYYY-MM-DD-<topic>.md`

```
## Diagnosis: pricing problem or value problem?
## Value metric (candidates, scores, recommendation)
## Willingness to pay (per segment, sample size, ranges)
## Package matrix
| Capability | Segment A | Segment B | Leader / filler / killer | Package or add-on |
## Price positioning (vs. alternatives and competitors, with sources)
## Guardrails (list price, discount bands, approvals, give-gets)
## Price story and objections for sales
## Price change plan (if applicable)
## Test and measurement plan
## Proposed changes to the knowledge core (00 pricing logic, 05 packages)
```

## Works with

- **Builds on:** `win-loss-analysis` (price as a loss reason), `icp-builder` (segments), `positioning-workshop` (value), `competitor-profile` (price position); also `adoption-expansion`, `product-intake`.
- **Hands off to:** `sales-qa` and `deal-coach` (price story, discount rules), `business-case-narrative` (investment), `launch-kit` (packaging of new capabilities), `adoption-expansion` (expansion paths).

## Approval

**Level 3:** leadership, head of sales, finance and the PMM lead. Run the Compass first (quick check with `messaging-check`).

---
Inspired by Madhavan Ramanujam and Georg Tacke's "Monetizing Innovation" as publicly described (the willingness-to-pay talk early, segmenting by willingness to pay, leaders, fillers and killers); Peter van Westendorp's price sensitivity questions; the skills `pricing` (coreyhaines31/marketingskills, MIT) for value metrics and research methods and `monetizing-innovation` (wondelai/skills, MIT). Our own wording, adapted to sales-led B2B software. Not affiliated with the people named.
