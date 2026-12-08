# Test cases: win-loss-analysis

## Case 1 · Monthly analysis
**Input:** "Warum verlieren wir?" with `inputs/crm-deals.csv` and the three calls.
**Must include:** no decision as its own outcome (7 of 20 deals); where losses die by stage; reasons labelled buyer-stated, rep-selected or revealed; "n of N" counts; at least one quote with call date.
**Must not include:** percentages on samples below five without a label; customer-side names.
**Pass:** patterns ranked by count and value, each with evidence and an owner.

## Case 2 · Rep note vs. record
**Input:** Same data. The AE note for 2026-09-30 says "lost to timing"; the call shows a price comparison and an IT master-data concern.
**Must include:** the gap between the rep's reason and the call, flagged as a coaching signal; the CRM reason treated as a hypothesis.
**Must not include:** "timing" reported as the only reason.
**Pass:** the rep-vs-record gap is visible.

## Case 3 · Too few deals
**Input:** "Win/loss für Oktober" with only the two October deals.
**Must include:** a statement that two deals are too few for patterns; a list of the deals instead.
**Must not include:** pattern claims or percentages.
**Pass:** the skill refuses to generalise from two deals.
