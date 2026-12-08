---
name: sales-narrative
description: Derives a sales pitch and sales deck for B2B software from the approved core story - opening with a market insight, value themes with proof, objections, variants per persona, and a talk track for discovery and demo. Use for a sales pitch, sales deck, pitch story, first call, demo story or talk track.
---

# Sales narrative

Marketing tells stories to win attention. Sales tells stories to make a decision possible inside the buying group. This skill turns the core story into a pitch reps can run in a conversation, with pauses for questions and proof for skeptics.

Prerequisite: an approved core story from `strategic-narrative`, or at least `02-positioning-messaging.md`.

Read `knowledge-core/governance.md` first.

## Triggers

- A new sales deck, or a new pitch after repositioning
- Reps pitch features instead of value; discovery stays shallow
- A new segment, persona or market (e.g. mid-market vs. enterprise)

## Inputs

- The core story (approved in `outputs/strategic-narrative/` or the section in 02)
- `01-icp-personas.md` (buying group, triggers, objections)
- `03-competitors/` and current battlecards
- `04-proof-library.md`, `07-market.md` (the insight and the shift the pitch opens with)
- Optional: 3–5 recorded first calls (the best and the weakest)
- `07-market.md`, section "Regional buying specifics", for the objections and proof buyers in each region expect

## Steps

1. **Open with an insight.** One sentence about the market that the buyer can confirm or dispute. Not an introduction of the vendor. With a source.
2. **Mirror the default.** How do comparable companies solve this today? Phrase it as a question so the buyer tells their own story.
3. **Set the criteria.** How should a good solution be judged? Choose criteria that reflect the value in 02: fair, understandable, without naming competitors.
4. **Value themes.** At most three, each with the problem in customer language, the capability, proof (proof ID) and a demo moment.
5. **Pre-empt objections.** The three most common from win/loss and 01, each with answer and proof.
6. **Variants per persona.** For each role in the buying group: which value theme first, which number, which word. One pitch, not five.
7. **Discovery questions.** 2–3 open questions per element that let the buyer tell their own story.
8. **Demo story.** The demo follows the value themes, not the menu. One "aha" moment per theme, three minutes at most.
9. **Close.** The small choice from the core story as a concrete next step with a date.

## Quality rules

- Every number has a proof ID. No uncovered percentage promises.
- Don't name competitors unless the buyer asks; then answer fairly per the battlecard.
- Scannable slides: one statement per slide, customer language, no buzzwords.
- Form of address per `00-company.md` (internal guide vs. customer-facing slides).

## Output

`outputs/sales-narrative/YYYY-MM-DD-<segment>.md`:

- pitch flow (insight → default → criteria → value themes → proof → objections → next step)
- slide outline with speaker notes
- persona matrix, discovery questions, demo story
- practice tasks for `rep-onboarding`

## Works with

- **Builds on:** `strategic-narrative` or 02, `icp-builder`, `battlecard-update`, 04 and 07; also `market-moment-campaign`, `positioning-workshop`, `story-bank`.
- **Hands off to:** `deal-coach`, `story-bank`, `rep-onboarding`, `content-writer` (sales one-pagers).

## Approval

**Level 2:** PMM lead and head of sales. Run the Compass first (quick check with `messaging-check`). Test: two reps pitch live, a manager scores them against a checklist.

---
Inspired by April Dunford's publicly described approach to the sales pitch ("Sales Pitch"; her writing on sales-first storytelling) and the skill `sales-enablement` (coreyhaines31/marketingskills, MIT). Our own wording. Not affiliated with the people named.
