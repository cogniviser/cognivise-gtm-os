---
name: battlecard-update
description: Creates or updates a one-page battlecard against a competitor, based on the competitor profile, the radar and win/loss evidence. Use for a battlecard, a competitive comparison for sales, or "how do we win against X".
---

# Battlecard update

**Step 2 · Derive the foundations**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Read `knowledge-core/governance.md` first.

## Triggers

After a high-relevance radar signal, after the monthly win/loss review, or on request.

## Not for

- The full competitor analysis → `competitor-profile`
- Preparing one deal against this competitor → `deal-coach`
- Weekly news about competitors → `competitive-radar`

## Inputs

- `knowledge-core/03-competitors/<name>.md`
- Latest outputs in `outputs/competitive-radar/` and `outputs/win-loss-analysis/`
- `02-positioning-messaging.md`, `04-proof-library.md`
- The previous battlecard, if any

## Steps

1. **Does this competitor deserve a card?** Check how often it appears in deals (n in the last two quarters) and the win rate with and without it. A rarely seen competitor gets the one-line **quick dismiss** instead of a full card: what to say when a buyer only mentions it.
2. What changed since the last version? Update only those parts.
3. Build the battlecard in the fixed structure below, one page at most (about 600 words). Every point follows **fact → impact → act**: what is true (with source and date), what it means for this buyer, what the rep says or asks. A rep must be able to use it in ten seconds during a call.
4. Derive "When we win" and "When we lose" from win/loss evidence only, with counts ("we won 7 of 11 against them where the buyer needed …"). "When we lose" is honest and says what we do about it.
5. **Objections.** Classify each before answering: a real objection (a reason not to buy), a negotiation move (a reason to buy cheaper) or indecision (fear of getting it wrong). They need different answers; never answer a fit or trust objection with a discount. Order by how often reps hear them. Answer briefly with proof; missing proof is `[PROOF NEEDED: claim]`, never an adjective.
6. **Price card:** how they price (public sources with date, at most 30 days old), total cost over three years against ours, and how to answer "they're cheaper".
7. **How they sell:** their usual tactics (discounts at quarter end, bundling, fear about switching) and the counter-move.
8. Flag traps: statements sales should **not** make (unprovable, legally sensitive).
9. **Landmines:** two or three discovery questions that surface a weakness of the competitor honestly, without naming it, because they are about the buyer's needs.
10. **Log what happened.** After calls where the card was used, add one line to `outputs/battlecard-update/_outcomes.md`: date, deal, which answer was used, did it land (next step agreed, objection dropped) or not. Answers that keep failing go to `objection-library` and the next card version.
11. **Set an expiry date** (default three months, or the next major release of either side) and list what would trigger an earlier update.

## Quality rules

- Fair and fact-based, no disparagement.
- Every statement about the competitor has a source and a date.
- Readable in two minutes.
- Never a card without "Their strengths". Reps who hear only weaknesses lose credibility in the first real objection.
- Trap questions only where we hold documented proof.

## Done when

- [ ] Frequency (n) and win rate with and without this competitor; card or quick dismiss decided
- [ ] Every point in fact → impact → act; source and date on every fact
- [ ] Wins and losses with counts; their strengths named
- [ ] Objections classified and ranked by frequency; gaps as `[PROOF NEEDED]`
- [ ] Price facts no older than 30 days; expiry date set

## Output

`outputs/battlecard-update/YYYY-MM-DD-<competitor>.md`

```
# Battlecard: [us] vs. [competitor] · as of [date] · version [n]
## In 30 seconds
## Quick dismiss (one sentence, when they are only mentioned)
## When we win (evidence)
## When we lose (honestly)
## Their strengths, and how we handle them
## Objections and answers
| They say | Type (objection / negotiation / indecision) | How often | We say | Proof |
## Price card (as of …)
## How they sell, and our counter-move
## Discovery questions that surface our strengths (landmines)
## Don't say
## Changes since the last version
## Valid until · update triggers
```

## Works with

- **Builds on:** `competitor-profile`, `competitive-radar` and `win-loss-analysis`; also `knowledge-core-refresh`, `objection-library`.
- **Hands off to:** `deal-coach`, `sales-qa`, `rep-onboarding`, `sales-narrative` (objections); also `team-playbooks`, `partner-enablement`.

## Approval

**Level 2:** PMM lead. Run the Compass first (quick check with `messaging-check`). Then distribute through the enablement tool or CRM.

---
Inspired by the publicly described Klue battlecard practice (fact, impact, act) and the skills `battlecard-builder` and `objection-handling` (LeadMagic/gtm-skills), `battlecard` and `objection-mining` (swan-gtm/gtm-skills, MIT), `handle-objection` (anthropics/knowledge-work-plugins: objection vs. negotiation) and `objection-handling` (sidchaudhary/gtm-skills, MIT: missing proof stays visible). Expressed in our own words; not affiliated.
