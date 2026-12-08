# Questions: battlecard-update

## Quick questions when there is no knowledge core

Ask in one message. Each skipped answer becomes a numbered assumption on the card.

1. Which competitor, and what is their website? (required)
2. In roughly how many deals did you meet them in the last twelve months, and how many did you win, lose or end without a decision? Default if skipped: no counts; the card becomes a quick dismiss card.
3. When you win against them, what tipped it? One or two reasons. Default: `[OPEN: win reasons – recommendation: run win-loss-analysis]`.
4. When you lose, what tipped it? Default: `[OPEN: loss reasons – recommendation: ask two reps who lost against them]`.
5. Which proof may you show prospects: case studies, numbers or certificates with written approval? Default: no proof on the card; gaps as `[PROOF NEEDED]`.

## Intake for the deal view

The single list of deal-view variables. Ask once, in one message, only what the request and `~~CRM` don't already say.

| Variable | Question | Options | Default if skipped |
|---|---|---|---|
| Competitor | Which competitor? | a vendor, the ERP module, status quo | required |
| Role | Are you the AE, SDR, solutions engineer, CSM or a partner? | AE, SDR, solutions engineer, CSM, partner | AE |
| Persona | Who will you talk to? | economic buyer, champion, technical evaluator, procurement, end user | general buyer |
| Stage | Where is the deal? | prospecting, discovery, evaluation, negotiation, renewal | evaluation |
| Their status | Is the competitor in place, alongside us, or in the final two? | incumbent, alongside us, final two, status quo | alongside us |

Optional, never asked on its own: "Did the buyer say something about them? Paste it." A pasted buyer statement is the buyer's claim, not a fact. It becomes the first objection on the view, answered with a question unless a source backs it.

## Gap questions (one per run, only when the answer changes the card)

| Gap | Question | If skipped |
|---|---|---|
| Price older than 30 days and no web access | "Their price on file is from <date>. Can you check their pricing page or paste it?" | "Check before use: re-check before quoting"; add to `gaps.md` |
| No deal counts | "Can you export closed deals from the last four quarters with the competitor field?" | quick dismiss card; add to `gaps.md` |
| Profile older than 90 days | "The profile is from <date>. Has anything changed that you know of?" | facts listed under "Check before use" |

## Outcome question

Only if the competitor or the result is missing: "Which competitor, and did you win, lose or end without a decision?" Never ask for an account or a person.
