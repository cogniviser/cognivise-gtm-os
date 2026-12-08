---
name: sales-narrative
description: Derives a sales pitch and sales deck for B2B software from the approved core story - opening with a market insight, value themes with proof, objections, variants per persona, and a talk track for discovery and demo. Use for a sales pitch, sales deck, pitch story, first call, demo story or talk track.
---

# Sales narrative

**Step 2 · Derive the foundations**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Marketing tells stories to win attention. Sales tells stories to make a decision possible inside the buying group. This skill turns the core story into a pitch reps can run in a conversation, with pauses for questions and proof for skeptics.

Prerequisite: an approved core story from `strategic-narrative`, or at least `02-positioning-messaging.md`.

Read `knowledge-core/governance.md` first.

## Triggers

- A new sales deck, or a new pitch after repositioning
- Reps pitch features instead of value; discovery stays shallow
- A new segment, persona or market (e.g. mid-market vs. enterprise)

## Not for

- Preparing one deal → `deal-coach`
- The core story itself → `strategic-narrative`
- One-page comparison against a competitor → `battlecard-update`

## Inputs

- The core story (approved in `outputs/strategic-narrative/` or the section in 02)
- `01-icp-personas.md` (buying group, triggers, objections)
- `03-competitors/` and current battlecards
- `04-proof-library.md`, `07-market.md` (the insight and the shift the pitch opens with)
- Optional: 3–5 recorded first calls (the best and the weakest)
- `07-market.md`, section "Regional buying specifics", for the objections and proof buyers in each region expect

## Steps

0. **Critique first, if a deck exists.** Does it open with the vendor? Is the status quo named as an alternative? Is there a reason to act now? Is value written per role? Is every claim sourced? Are the objections the ones reps actually hear? Name the gaps, then rewrite.
1. **Open with an insight.** One sentence about the market that the buyer can confirm or dispute. Not an introduction of the vendor. With a source.
2. **Mirror the default.** How do comparable companies solve this today? Phrase it as a question so the buyer tells their own story.
3. **Set the criteria.** How should a good solution be judged? Choose criteria that reflect the value in 02: fair, understandable, without naming competitors.
4. **Why change, why now, why us, in that order.** What does the status quo cost, in the buyer's units? What makes waiting expensive (a deadline, a regulation, a renewal, a growth step)? Without a "why now", deals slip into next year's budget. Only then: value themes, at most three, each with the problem in customer language, the capability, proof (proof ID) and a demo moment. Differentiation the buyer can't check is a claim, not a reason.
5. **Pre-empt objections.** The three most common from win/loss and 01, each with answer and proof.
6. **Variants per persona.** For each role in the buying group (user, buyer or procurement, technical evaluator, finance, sponsor): what they care about, what they fear, which value theme first, which number, which word. One pitch, not five. The champion must be able to retell it in meetings we don't attend.
7. **Discovery questions.** 2–3 open questions per element that let the buyer tell their own story.
8. **Demo story.** One objective: what should the buyer think or decide at the end? Open with their world and get agreement before showing anything. Pick the shortest path, two to four scenes, and cut the rest. In each scene, say the value, then show the feature as evidence. Mark the "aha" moment and slow down there. Transitions follow the buyer's logic, not the menu. Sample data is realistic; results you can't back are marked `[OPEN]`. Plan variants: first call (short, discovery-heavy), technical deep dive, executive overview.
9. **Close.** Recap the value in the buyer's words; the small choice from the core story as a concrete next step with a date.
10. **Do-not-say list.** Claims that are outdated, unprovable or invite a counter-attack; roadmap items that aren't released. Teams skip this list most often, and it protects the most deals.
11. **Buying-job map.** For each buying step (understand the problem, explore options, set requirements, choose, justify internally), name the asset and the role it serves. An asset without a step and a role is a candidate for deletion.

## Quality rules

- Every number has a proof ID. No uncovered percentage promises.
- Don't name competitors unless the buyer asks; then answer fairly per the battlecard.
- Scannable slides: one statement per slide, customer language, no buzzwords.
- Form of address per `00-company.md` (internal guide vs. customer-facing slides).
- Trap questions (questions that lead the buyer to a weakness of the alternative) only where we hold documented proof. A guess hands the competitor the stage.
- Build it with sales: test the draft with two or three reps on real accounts before approval.

## Done when

- [ ] Opens with an insight with a source, not with the company
- [ ] Why change, why now, why us in that order; status quo named as an alternative
- [ ] Value per role with "cares about" and "fears"
- [ ] Every number with a proof ID; do-not-say list present
- [ ] Demo: one objective, two to four scenes, the "aha" marked
- [ ] Buying-job map with an asset and a role per step

## Output

`outputs/sales-narrative/YYYY-MM-DD-<segment>.md`:

- pitch flow (insight → default → criteria → value themes → proof → objections → next step)
- slide outline with speaker notes
- persona matrix (cares about, fears, value theme, number), discovery questions, demo story
- do-not-say list and buying-job map
- practice tasks for `rep-onboarding`

## Works with

- **Builds on:** `strategic-narrative` or 02, `icp-builder`, `battlecard-update`, 04 and 07; also `market-moment-campaign`, `positioning-workshop`, `story-bank`, `knowledge-core-refresh`, `market-landscape`, `customer-language-bank`, `objection-library`.
- **Hands off to:** `deal-coach`, `story-bank`, `rep-onboarding`, `content-writer` (sales one-pagers); also `abm-play`, `messaging-check`, `team-playbooks`, `partner-enablement`.

## Approval

**Level 2:** PMM lead and head of sales. Run the Compass first (quick check with `messaging-check`). Test: two reps pitch live, a manager scores them against a checklist.

---
Inspired by April Dunford's publicly described approach to the sales pitch ("Sales Pitch"; her writing on sales-first storytelling) and the skill `sales-enablement` (coreyhaines31/marketingskills, MIT); ideas from `sales-value-narrative` and `buying-journey-enablement` (deanpeters/Product-Manager-Skills: why change, why now, why us; value per role; do-not-say list; buying jobs), `sales-demo-script` (mohitagw15856/pm-claude-skills, MIT) and `demo-scripts` (LeadMagic/gtm-skills). Our own wording. Not affiliated with the people named.
