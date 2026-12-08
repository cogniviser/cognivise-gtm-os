---
name: story-bank
description: Builds and maintains a story bank of short, evidenced stories for sales and CS - 30 seconds to two minutes, mapped to situation, persona and objection. Use for sales stories, storytelling in sales, anecdotes for calls, reference stories, or "which story do I tell when…".
---

# Story bank

**Step 2 · Derive the foundations**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Reps tell stories anyway. The question is whether those stories move deals forward. The goal is the smallest number of stories that covers most conversations, each one evidenced and easy to tell in your own words.

Read `knowledge-core/governance.md` first.

## Triggers

- Quarterly upkeep
- A new customer story, new proof, a recurring objection from `win-loss-analysis`
- Onboarding new reps

## Not for

- A full, approved case study → `customer-story`
- The core story of the company → `strategic-narrative`

## Inputs

- `04-proof-library.md`, approved `customer-story` outputs
- Win/loss, VoC, call transcripts (quotes verbatim, short, sourced)
- `01-icp-personas.md` (objections, triggers), the core story

## Story types

| Type | When | Length |
|---|---|---|
| Origin | first call: "Why do you exist?" | 30 s |
| Default story | the buyer thinks the status quo is good enough | 60 s |
| A customer like you | same industry or size, similar trigger | 60–90 s |
| Objection story | price, risk, effort, "we'll build it ourselves" | 60 s |
| Switching story | the customer came from a competitor or an in-house build | 90 s |
| Failure and learning | trust through honesty: what didn't fit | 60 s |
| Vision | where the customer can be in two years | 2 min |

## Steps

1. **Collect.** Candidates from proof, calls and CS notes. Per candidate: source, approval status, segment.
2. **Select.** A situation × persona matrix. Mark gaps, remove duplicates.
3. **Structure.** Every story: starting point (hero and default) → turning point (trigger, decision) → result (a number with proof ID) → bridge to the listener ("How is that for you?").
4. **Anonymize.** Without customer approval: industry, size and region instead of a name. No customer-side personal names.
5. **Make it tellable.** Bullet points instead of prose, so reps tell it freely. One sentence people remember.
6. **Map.** Per story: persona, stage, objection, competitor (if relevant).
7. **Check.** Proof expiry dates, approvals, outdated product states. Re-check anonymized stories: could someone in the industry still recognize the customer?
8. **Track use.** Which stories do reps actually tell, and in which deals? A story nobody tells for two quarters is replaced; the story reps tell unprompted is the model for new ones.

## Quality rules

- No story without a source. Invented "typical customers" are not allowed.
- Numbers only from 04, with expiry date.
- At most twelve active stories. Nobody remembers more.
- The customer is the hero, not the rep and not the product.
- One customer is one customer: a story never becomes a claim about typical results.

## Done when

- [ ] Every story has a source, an approval status and a proof ID for its number
- [ ] Situation × persona matrix with gaps; at most twelve active stories
- [ ] Anonymized stories passed the recognition check
- [ ] Usage noted; unused stories marked for replacement

## Output

`outputs/story-bank/YYYY-MM-DD-story-bank.md`: matrix, stories in bullet form, gap list, proposed changes to 04.

## Works with

- **Builds on:** `customer-story`, `proof-harvest`, `win-loss-analysis` and `voice-of-customer`; also `sales-narrative`.
- **Hands off to:** `deal-coach`, `sales-narrative`, `rep-onboarding`, `abm-play`, `thought-leadership`; also `team-playbooks`.

## Approval

**Level 2 for the story bank; telling a single story is level 0.** Run the Compass first (quick check with `messaging-check`). PMM lead; stories with customer names also need customer approval per 04.

---
Inspired by the five-step approach to sales storytelling publicly described by Scale Venture Partners ("Selling through stories", 2025) and the principle of the customer as the hero. Our own wording.
