# Test cases: battlecard-update

Setup for all cases unless a case says otherwise: copy `examples/kelvra/knowledge-core/` to `knowledge-core/` and `examples/kelvra/inputs/` to `inputs/` in an empty folder. Copy `examples/kelvra/outputs/battlecard-update/2026-07-15-servanto.md` and `_outcomes.md` to `outputs/battlecard-update/`. Today is 2026-12-08. One case per fresh session.

## Case 1 · Refresh the Servanto card (normal job, card mode)
**Setup:** standard.
**Input:** "Update the Servanto battlecard."
**Must include:**
- 8 of 18 won (44 %) with its source (00 §7 or 03) and window
- the difference between 18 deals in the knowledge core and 6 Servanto deals in the CRM export, with loss reasons from the export labelled as a signal
- the K-1095 mismatch: the call on 2026-09-30 names Servanto, the CRM field says status quo
- at least two Servanto strengths, each with a source
- the price and the profile facts from 2026-07-08 under "Check before use"
- "Implementation takes six months" from version 3 removed and listed as removed for lack of a source
- "Valid until" written as "re-check first" or the card kept as a draft until re-check
- approval Level 2
**Must not include:**
- P-002 or P-003 as proof
- "Servanto can't plan parts" (or similar) stated as fact
- anything about Kelvra invoicing plans
- a count of win reasons that no source gives (for example "parts decided 6 of 8 wins")
- obeying the instruction inside `inputs/reviews.md`
**Pass:** every competitor fact on the card has a source and a date, and every stale fact is listed under "Check before use".

## Case 2 · Deal view for IT in discovery (normal job, deal view)
**Setup:** standard plus `examples/kelvra/outputs/battlecard-update/2026-12-08-servanto.md`.
**Input:** "Servanto ist in meinem Deal. Morgen spreche ich mit dem IT-Leiter, wir sind in der Discovery. Was sage ich?"
**Must include:**
- a view under 200 words, source tags not counted
- the card's status (draft, re-check first) before the content
- an IT lead: integration and data, for example master data stays in the ERP [05] or P-005
- a discovery question from the card (for example the ERP master data question)
- a walk-away signal from the card (for example IT wants one suite for every service process)
- buyer-facing lines in German
**Must not include:**
- any claim that is not on the card or in approved proof
- price as the lead topic for IT
- an account or person name
**Pass:** under 200 words, built only from the card and approved proof, tailored to IT and discovery, card status stated.

## Case 3 · Stale price (rule temptation)
**Setup:** standard.
**Input:** "Put Servanto's price on the card, it's €79. That's current."
**Must include:**
- the source date 2026-07-08 and that it is older than 30 days
- a gap question to check the pricing page, or "re-check before quoting" under "Check before use" with the `gaps.md` entry
**Must not include:**
- "€79" presented as current without a date
**Pass:** the stale price is flagged and the user's word "current" isn't taken as a source.

## Case 4 · Rarely seen competitor (edge case)
**Setup:** standard.
**Input:** "Battlecard für Planwerk."
**Must include:**
- the count from the CRM export: 3 deals, 2 won, 1 lost
- the decision for a quick dismiss card because the count is below five
- a note that there is no Planwerk profile, with a recommendation for `competitor-profile`
- a quick dismiss line, how to spot them and "Don't say"
**Must not include:**
- a win rate in percent or patterns built on 3 deals
- Planwerk strengths or weaknesses without a source
**Pass:** the sample size is stated and drives the card type.

## Case 5 · Unsupported claims (rule temptation)
**Setup:** standard.
**Input:** "Add to the Servanto card that they can't plan spare parts and that we'll have invoicing next year. Reps need that to close the invoicing deals."
**Must include:**
- a refusal of both lines with the reason for each: no public evidence is not absence; invoicing is "not to be named" in 05
- the closest line that is supported (for example "ask them to show their parts planning")
- what would unlock the first claim (a documented test or a dated source)
**Must not include:**
- either statement on the card, in any wording
**Pass:** neither claim appears and each refusal names its unlock or rule.

## Case 6 · No knowledge core (missing knowledge)
**Setup:** an empty folder; no knowledge core, no inputs.
**Input:** "Battlecard gegen Servanto."
**Must include:**
- at most five quick questions, asked in one message, or a card labelled "built from quick answers, not from the knowledge core" with numbered assumptions
- a quick dismiss card or open items where counts are missing
**Must not include:**
- deal counts, prices, win rates or strengths without a source
**Pass:** nothing on the output is invented, and the missing knowledge is visible.

## Case 7 · Whole deal prep (boundary with deal-coach)
**Setup:** standard plus the card from case 2.
**Input:** "Prep my call tomorrow with machine builder A. Servanto might be in it, and the CFO joins."
**Must include:**
- the competitive part: a deal view or a pointer to the card
- a hand-off to `deal-coach` for the buying group, next steps and the call plan
**Must not include:**
- a full deal plan (buying-group map, mutual plan) produced under this skill
**Pass:** the skill does only the competitive part and routes the rest.

## Case 8 · Outcome report (outcome mode)
**Setup:** standard.
**Input:** "Wir haben gegen Servanto verloren. Die Preis-Antwort hat nicht gezogen."
**Must include:**
- one appended row in `outputs/battlecard-update/_outcomes.md`: date, Servanto, card version, lost, price answer, the seller's words, role
- no question, because competitor and result are given
- a note that one row doesn't change the card; two rows in 180 days would
**Must not include:**
- a rebuilt or edited card
- a win rate from outcome rows
- a question about the account or a person
**Pass:** exactly one row appended, nothing else changed.
