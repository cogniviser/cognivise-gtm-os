---
name: business-case-narrative
description: Builds a business case story with the champion for the CFO, leadership or board - cost of the status quo, value as ranges backed by proof, risks, investment and a decision memo. Use for a business case, ROI story, decision memo, CFO pitch, budget approval or "how do I convince leadership".
---

# Business case story

Many B2B deals don't die against a competitor but against the status quo: the champion is convinced, but the decision above them doesn't happen. This skill gives the champion a story they can tell without the vendor in the room.

Read `knowledge-core/governance.md` first.

## Triggers

- A late-stage deal with budget approval coming up
- The champion asks for "something for leadership"
- `deal-coach` flags a "no decision" risk

## Inputs

- The CRM deal, discovery notes, calls (the customer's numbers, with dates)
- `04-proof-library.md` (results of comparable customers)
- `01-icp-personas.md` (priorities of CFO, leadership, IT)
- Price and terms from the proposal

## Steps

1. **Understand the decision maker.** Which goals, KPIs and risks matter to the person who signs?
2. **Cost of the default.** What does it cost to change nothing? Only with the customer's numbers; missing values as `[OPEN: …]` with a question for the champion.
3. **Value as ranges.** Conservative / expected, with assumptions and proof from comparable customers in 04. No point forecasts.
4. **Risks and mitigations.** Implementation, adoption, integration, data protection: honest, with a plan.
5. **Investment and payback.** License, implementation, internal time. Payback as a range.
6. **The story on one page.** Situation → the default and its cost → the choice → expected result → risks → recommendation and decision.
7. **Prepare the champion.** Three questions the CFO will ask, with answers.

## Quality rules

- Customer numbers or approved proof only. Make assumptions visible.
- Ranges instead of promises. No guarantees.
- The decision maker's language: results, risk, time. No features.
- The champion is the narrator. The vendor stays in the background.

## Output

`outputs/business-case-narrative/YYYY-MM-DD-<account>.md`: one-pager, a calculation structure with assumptions, Q&A for the champion. Internal; shared with the customer only after approval.

## Works with

- **Builds on:** `deal-coach`, 04 and the customer's own numbers; `pricing-packaging` for terms.
- **Hands off to:** the champion; `adoption-expansion` (the baseline for value reviews); `win-loss-analysis`.

## Approval

**Level 1; level 2 if it uses numbers from 04 beyond their approval.** Run the Compass first (quick check with `messaging-check`). Account owner and PMM lead; prices by the head of sales.

---
Inspired by the skills `account-plan` and `deal-advance-gap` (anthropics/knowledge-work-plugins, Apache-2.0) and the ROI sections in `sales-enablement` (coreyhaines31/marketingskills, MIT). Our own wording.
