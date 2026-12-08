# Battlecard update: one trusted card per competitor, and a short view for each deal

Reps don't read long competitive documents during a deal. They read one page five minutes before a call and repeat what they remember. This skill keeps that page current for every competitor that shows up in your deals often enough to matter. It also turns the card into a short view for one rep, one buyer and one deal stage. Every line carries a source and a date, so reps can trust it and the competitor could read it without finding a false claim.

## Use it when

- a competitor shows up in five or more closed deals a year and nobody has written a card for it
- a card is older than three months, a price changed, or the win/loss review found something new
- a rep writes "Servanto is in my deal, the CFO is in the evaluation. What do I say?"
- a rep reports that an answer worked, or didn't

Don't use it for the full analysis of a competitor (`competitor-profile`), for preparing a whole deal (`deal-coach`) or for objections that have nothing to do with a competitor (`objection-library`).

## Before you start

1. You need `knowledge-core/03-competitors/<competitor>.md`, approved proof in `04-proof-library.md` and, ideally, `09-objections.md`. Without them, the skill asks up to five quick questions and labels the card as built from quick answers.
2. Export closed deals from the last four quarters with the competitor field, or connect your CRM. Call transcripts help: they show competitors the CRM field misses.
3. Type: "Update the Servanto battlecard." or, as a rep, "Servanto is in my deal, CFO, evaluation."

## What you get back

- **Card:** one page under 500 words. It covers what to say first, how to spot the competitor, when you win and lose (with counts), their strengths and your answer, up to five objections, up to three discovery questions with documented answers, the price card and what not to say. Below the page: the evidence log, changes since the last version and proposed updates to the knowledge core. Saved to `outputs/battlecard-update/`, one file per version.
- **Deal view:** under 200 words for one rep, built only from the card.
- **Outcome:** one line in `outputs/battlecard-update/_outcomes.md`.

An excerpt from the Kelvra example (`examples/kelvra/outputs/battlecard-update/2026-12-08-servanto.md`):

> We win when return visits for missing parts hurt, because we plan technicians and parts together (P-001).
>
> | Loss | price, 2 of 4 [CRM, rep-entered] | ask what a return visit costs |

## How it stays accurate

- It counts first. With fewer than five deals against a competitor, you get a short quick dismiss card instead of percentages built on three deals.
- It writes "no public evidence of X, as of date", never "they can't do X".
- Prices older than 30 days and other facts older than 90 days appear under "Check before use". The card stays a draft until someone re-checks them.
- It uses only approved, unexpired proof. It follows your roadmap rules, even when a roadmap item would answer a loss.
- The PMM lead approves the card (Level 2). A rep's deal view needs no approval when the card is approved and valid.

## How it learns

Reps report outcomes in one sentence. From two reports in 180 days, the card shows them, labelled as seller-reported. An answer that fails twice goes to the objection library. Each refresh proposes changes to the competitor profile and the objection library for the PMM to accept.

## Status

Tested: 8 of 8 cases passed on 2026-12-08 with claude-opus-5-5, each run by an independent agent that saw only the skill and Kelvra. The runs found seven weak spots, which are fixed; the fixes have not been re-run yet. Not yet proven with a real company: check the first cards against your own judgement. Details: `evals/results.md`.
