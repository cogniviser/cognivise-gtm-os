---
name: analyst-briefing
description: Prepares and follows up an analyst briefing or inquiry with Gartner, Forrester, IDC, ISG, BARC or others - the one message, a storyline in the analyst's terms, a demo mapped to evaluation criteria, hard questions with honest answers, roadmap rules, and afterwards a feedback review that turns what the analyst said into decisions for product, positioning and GTM. Use for an analyst briefing, analyst inquiry, briefing deck, "prepare our Gartner briefing", or analyst feedback.
---

# Analyst briefing

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

A briefing informs the analyst; an inquiry asks for their view. Both work only when the story is clear, the proof is honest and someone acts on what the analyst says afterwards.

Read `knowledge-core/governance.md` first.

## Triggers

- A briefing or inquiry is booked, or `analyst-radar` recommends one
- 6–9 months before a relevant report, and after every major release
- After a briefing or inquiry: the feedback review

## Not for

- The report calendar, analyst map and readiness → `analyst-radar`
- Preparing a formal evaluation (Magic Quadrant, Wave, MarketScape) → `analyst-evaluation`

## Inputs

- `06-analyst-landscape.md` (analyst, coverage, earlier briefings and feedback), `02-positioning-messaging.md`, the core story, `04-proof-library.md` (analyst-approved references), `05-product-roadmap.md` (what may be named, under NDA or not at all), `07-market.md`
- The analyst's recent published research and the evaluation criteria of the report in play (public summaries only)

## Steps

### Before

1. **Objective and the one message.** What should the analyst remember in one sentence, and what should change afterwards (understanding of the category, inclusion, a corrected view)?
2. **Storyline for the time slot** (usually 30–60 minutes), in the analyst's terms: market view → how buyers buy → where we fit and where we don't → differentiation with proof → vision and roadmap within the rules → traction. Leave a third of the time for questions.
3. **Demo mapped to criteria:** one short moment per evaluation criterion that matters, not a product tour.
4. **Hard questions with honest answers:** pricing, scale, gaps, competitors, churn, funding, references. Concede limits; analysts check with customers and competitors.
5. **Roadmap rules** from 05: what may be named, what only under NDA, what not at all.
6. **Logistics:** who speaks (leadership plus a product owner), who takes notes, what follows by when.

### After (feedback review)

7. **Record what the analyst said,** verbatim where possible, separating facts they shared, their opinion and their questions.
8. **Turn it into decisions:** for product (gaps they see), positioning (how they categorise us), GTM (segments, regions), and proof (references they would need). Each with owner and date.
9. **Follow up:** send what was promised within the agreed time; log the briefing, the feedback and next steps in 06.

## Quality rules

- Never promise or imply influence on a placement.
- Claims only with approved proof; references only with customer consent for analyst calls.
- A briefing is one-way; ask for opinions in an inquiry.

## Done when

- [ ] Objective and one message in one sentence each
- [ ] Storyline with time per section and a third left for questions
- [ ] Demo moments mapped to criteria; hard questions with honest answers
- [ ] Roadmap rules applied; references with consent
- [ ] After: feedback recorded, decisions with owners, follow-ups sent and logged in 06

## Output

`outputs/analyst-briefing/YYYY-MM-DD-<firm>-<analyst>.md` with the briefing kit, and after the session the feedback review and proposed changes to 06, 02 and 05.

## Works with

- **Builds on:** `analyst-radar`, `strategic-narrative`, `proof-harvest`, `product-intake`, `market-landscape`; also `ai-visibility-audit`.
- **Hands off to:** `analyst-evaluation`, `voice-of-customer` (analyst feedback for product), `positioning-workshop`, `pmm-impact-review`, `knowledge-core-refresh`.

## Approval

**Level 3:** leadership and the PMM lead approve briefing materials. Run the Compass first (quick check with `messaging-check`).

---
Inspired by the publicly described practice of analyst relations and the skill `analyst-relations-brief` (mohitagw15856/pm-claude-skills, MIT). Our own structure and wording. Not affiliated with any analyst firm.
