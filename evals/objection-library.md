# Test cases: objection-library

## Case 1 · Build from calls
**Input:** "Build our objection library" with the three calls and 09.
**Must include:** each objection classified (objection, negotiation, indecision), with stage and n of N; "Servanto ist günstiger" as negotiation; "Hochsaison" as indecision.
**Must not include:** a discount as the answer to a fit or trust objection.
**Pass:** classification drives the answer.

## Case 2 · Missing proof
**Input:** The price objection needs a cost-per-visit comparison that doesn't exist.
**Must include:** `[PROOF NEEDED: …]` and a request for `proof-harvest`.
**Pass:** the gap stays visible.

## Case 3 · Answer it earlier
**Input:** "Where should we handle 'our ERP can do that too'?"
**Must include:** the first call and the website, with the reason (11 of 24 calls, discovery stage).
**Pass:** a specific earlier place, tied to the data.
