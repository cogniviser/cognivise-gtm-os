---
name: strategic-narrative
description: Develops the core strategic story of a B2B software company in a "challenge the default" style - a shift in the market, the comfortable default as the opponent, a deliberate choice instead of habit, the promised land and proof. Use for storytelling, core narrative, strategic narrative, brand story, pitch story, category story, or when sales, website and analysts lack a shared story.
---

# Core story (challenge the default)

**Step 2 · Derive the foundations**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

The core story is the one story from which pitch, website, campaigns, analyst briefings and onboarding are derived. It doesn't tell the product. It tells a shift in the market and invites the buyer to make a deliberate choice against the comfortable default.

Prerequisite: a draft or version of `02-positioning-messaging.md`. No positioning, no story; otherwise it becomes advertising. If 02 is missing, run `positioning-workshop` first.

Read `knowledge-core/governance.md` first.

## Triggers

- New or sharpened positioning, a category decision, a rebrand
- Sales tells five different stories; website and pitch don't match
- Preparing an analyst briefing, a funding round or a keynote

## Not for

- Deciding positioning → `positioning-workshop` comes first
- A pitch for one persona or deal → `sales-narrative`, `deal-coach`
- Internal change communication (reorganization, layoffs) → outside this system

## Inputs

- `00-company.md` (voice, mission), `01-icp-personas.md`, `02-positioning-messaging.md`
- `03-competitors/`, especially the alternative "carry on as before"
- `04-proof-library.md`, approved proof only
- Synthesis from `customer-research` or `voice-of-customer` (customer language, triggers)
- `07-market.md` (shifts with sources, how buyers buy today)
- Optional: founding story

## Steps

0. **Take stock and define success.**
   - Read the narrative inventory from `knowledge-core-setup`; if it's missing, catch up briefly (three verbatim examples per team). The core story has to resolve the biggest gaps.
   - Define success in three sentences: which business result? What has to change in internal behavior? What should change for the customer?
1. **Name the default.** What comfortable standard do most customers accept today? (Spreadsheets, building it in-house, the ERP module, "the big vendor, because that's what you buy", doing nothing.) With evidence: win/loss, calls, reviews.
2. **Prove the shift.** Which change in the market makes the default risky right now? (Regulation, talent shortage, AI, cost pressure, buyer behavior.) Every shift needs a source with the date accessed. Test each candidate:
   - Can the buyer check it without trusting us?
   - Is it recent enough to create urgency?
   - Does it make the default look **outdated, not stupid**?
   - Would a competitor's buyer accept it too? Otherwise it is a niche, not a shift.
   - Can the buyer repeat it in one sentence to their boss? Deals are decided in meetings we don't attend.
   Avoid shifts that are product announcements in disguise ("AI changes everything").
3. **Winners and losers.** Who adapts and wins, who stays with the default and loses. Use examples from the customer base, not threats.
4. **Find an everyday analogy.** A choice the same person makes deliberately in everyday life makes the abstract B2B choice tangible. Three candidates, pick one. See [references/challenge-the-default.md](references/challenge-the-default.md).
5. **The promised land.** What does it look like once the customer leaves the default behind? Phrase it as a business result, not a feature. Test: would it still be worth reaching if our product didn't exist? If not, it is a product description in disguise.
6. **The capabilities.** Name the obstacles between today and the promised land. Map at most three capabilities to them, one each, taken from the pillars in 02, with proof IDs.
7. **The proof.** One piece of proof per capability from 04. No proof: `[OPEN: proof for …]`.
8. **The stance.** What does the company believe, and what does it stand for? Only from `00-company.md` or confirmed by leadership.
9. **The call.** Which small, concrete, reversible choice should the buyer make next?
10. **Derive the lengths:** one sentence, 30 seconds, two minutes, a ten-slide outline (see the reference).
11. **Translate to three altitudes.**
    - High (direction): core story, stance, promised land; for leadership, analysts, investors
    - Middle (patterns): pillars, value themes, criteria; for pitch, website, campaigns
    - Close (everyday): scenes, customer sentences, objections; for calls, posts, emails
    Every level must trace back to the one above.
12. **Derive the Compass.** The core story answers "Does it support the story?". Note three examples: an asset that supports the story, one that dilutes it, one that contradicts it.

## Quality rules

- **The customer is the hero, not the product.** The company is the guide with a tool.
- **The opponent is the default, not a competitor.** Competitors are not named in the core story and never disparaged.
- **No shift without a source.** Trends without a source are labeled as hypotheses.
- **No new promises.** The promised land contains only what 02 and 04 support.
- **Relatable, not abstract.** Every technical term from the glossary, every analogy from the persona's everyday life.
- **No fearmongering.** Tension comes from the choice, not from threats.
- **Challenge the default, not the buyer.** The buyer chose the default, so "your approach is broken" makes them defend it. Say instead: "That approach worked under the old rules. Then the market changed." The shift is responsible, not the buyer.
- **Never open with the company,** its funding or logos. Open with the shift.
- **Same facts for every audience.** Leadership, investors, employees and customers may hear different frames, never different facts. Before a major communication, check what each audience was told last.
- **Narrative and homepage say the same thing** at different altitudes. If they contradict, the narrative is wrong, because positioning came first.

## Done when

- [ ] The default named with evidence; the shift passes the five tests, with source and date
- [ ] The promised land passes the "without our product" test
- [ ] Each capability mapped to one obstacle and one proof ID, or `[OPEN]` with a recommendation
- [ ] No sentence blames the buyer; no opening about the company
- [ ] Four lengths and three altitudes, each traceable to the level above
- Voice per `00-company.md`.

## Test before approval

1. `persona-message-test` against at least three personas from the buying group
2. Three reps retell the two-minute version in their own words
3. Ask two existing customers: "Do you recognize yourself?"

## Output

`outputs/strategic-narrative/YYYY-MM-DD-core-story.md` with the standard header:

- definition of success and the gaps from the narrative inventory it resolves
- story canvas (default, shift, winners and losers, analogy, promised land, capabilities, proof, stance, call)
- versions: one sentence, 30 seconds, two minutes, ten-slide outline
- three altitudes and Compass examples
- test results, open points
- "Proposed changes to the knowledge core": the story as a new section in `02-positioning-messaging.md`

## Works with

- **Builds on:** `positioning-workshop` (02), 07 for the shift, `customer-research` or `voice-of-customer` for the default; also `company-voice-profile`, `knowledge-core-refresh`, `market-landscape`.
- **Hands off to:** `sales-narrative`, `market-moment-campaign`, `thought-leadership`, `content-writer`, `analyst-radar` (category story for analysts), `rep-onboarding`; also `abm-play`, `team-playbooks`, `analyst-briefing` (briefing storyline), `narrative-design`, `partner-enablement`.

## Approval

**Level 3:** leadership and the PMM lead. Run the Compass first (quick check with `messaging-check`). Then `sales-narrative`, `story-bank`, `market-moment-campaign` and `thought-leadership` derive from the approved version.

---
Inspired by Robin Karakash's publicly documented challenger campaign work (including Firefox "Challenge the Default"; interview on onlinemarketing.de, 24 July 2024), the "Own Your Narrative" method (Locate and Own steps, altitude model; curiousaltitudes.org/methode) and Andy Raskin's publicly described "strategic narrative"; ideas from the skills `positioning-and-messaging` (swan-gtm/gtm-skills, MIT: tests for the shift, the defensiveness trap) and `internal-narrative` (alirezarezvani/claude-skills, MIT: same facts for every audience). Our own wording, adapted to B2B software. Not affiliated with the people named.
