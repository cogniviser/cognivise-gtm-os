---
name: business-case-narrative
description: Builds a business case story with the champion for the CFO, leadership or board - cost of the status quo, value as ranges backed by proof, risks, investment and a decision memo. Use for a business case, ROI story, decision memo, CFO pitch, budget approval or "how do I convince leadership".
---

# Business case story

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Many B2B deals don't die against a competitor but against the status quo: the champion is convinced, but the decision above them doesn't happen. This skill gives the champion a story they can tell without the vendor in the room.

Read `knowledge-core/governance.md` first.

## Triggers

- A late-stage deal with budget approval coming up
- The champion asks for "something for leadership"
- `deal-coach` flags a "no decision" risk

## Not for

- A general ROI calculator for the website → `content-writer` with approved proof
- Pricing decisions → `pricing-packaging`
- Proving value to an existing customer → `adoption-expansion` (value review)

## Inputs

- The CRM deal, discovery notes, calls (the customer's numbers, with dates)
- `04-proof-library.md` (results of comparable customers)
- `01-icp-personas.md` (priorities of CFO, leadership, IT)
- Price and terms from the proposal

## Steps

1. **Understand the decision maker.** Which goals, KPIs and risks matter to the person who signs?
2. **Anchor on one root problem,** in the buyer's words, as a cause, not a symptom or a feature. Every euro in the case traces back to fixing it. Value that doesn't connect gets cut: unrelated "value" makes finance distrust the whole page.
3. **The baseline and the cost of the default.** What does it cost to change nothing? Use the customer's own numbers, in units they already track, not industry averages. Show the baseline so it can be checked. Each missing value becomes `[OPEN: … – ask the champion]`, a task to complete with them, not a guess. Without a baseline the case can't be defended: getting it comes first.
4. **Three scenarios.** Cautious, expected, upside, all on the same baseline. Make every assumption visible: improvement rate, time frame, which baseline. Cautious uses the low end of what comparable customers in 04 achieved; expected uses the middle. No point forecasts.
5. **The arithmetic on the page.** Per scenario: value minus total investment over the term (license, implementation, internal time), net result and payback. Round down, not up. **The cautious case alone must justify the investment.** If it doesn't, the case isn't ready: say so.
6. **Risks and mitigations.** Implementation, adoption, integration, data protection: honest, with a plan.
7. **The story on one page.** Situation → the default and its cost → the choice → three scenarios side by side → risks → recommendation and decision. Frame the range as fairness: "Even in the cautious case, the investment pays back in X months."
8. **Prepare the champion.** Three questions the CFO will ask, with answers. Invite the champion to change an assumption and recalculate: a case the buyer edits is a case the buyer owns.

## Quality rules

- Customer numbers or approved proof only. Make assumptions visible.
- Ranges instead of promises. No guarantees.
- The decision maker's language: results, risk, time. No features.
- The champion is the narrator. The vendor stays in the background.
- Never claim a cause the delivery team won't stand behind.

## Done when

- [ ] One root problem in the buyer's words; every value line traces back to it
- [ ] Baseline from the customer's own numbers, shown; gaps as tasks for the champion
- [ ] Three scenarios with visible assumptions and arithmetic, rounded down
- [ ] The cautious case justifies the investment, or the output says the case isn't ready
- [ ] One page the champion can forward without editing

## Output

`outputs/business-case-narrative/YYYY-MM-DD-<account>.md`: one-pager, the calculation with assumptions and arithmetic per scenario, the open baseline questions for the champion, Q&A for the CFO. Internal; shared with the customer only after approval.

## Works with

- **Builds on:** `deal-coach`, 04 and the customer's own numbers; `pricing-packaging` for terms.
- **Hands off to:** the champion; `adoption-expansion` (the baseline for value reviews); `win-loss-analysis`.

## Approval

**Level 1; level 2 if it uses numbers from 04 beyond their approval.** Run the Compass first (quick check with `messaging-check`). Account owner and PMM lead; prices by the head of sales.

---
Inspired by the skills `account-plan` and `deal-advance-gap` (anthropics/knowledge-work-plugins, Apache-2.0), the ROI sections in `sales-enablement` (coreyhaines31/marketingskills, MIT), `roi-business-case` (swan-gtm/gtm-skills, MIT: one root problem, the buyer's baseline, the cautious case must carry the decision) and `roi-calculator` (LeadMagic/gtm-skills: scenarios from customer-reported ranges). Our own wording.
