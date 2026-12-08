# Test cases: content-writer

## Case 1 · Landing page
**Input:** "Landing page for heads of service at machine builders, goal: book a 30-minute call."
**Must include:** first line about the reader's situation; claims with P-001 or P-004; customer words from 08; German with "Sie" (output language from 00); a CTA that says what happens.
**Must not include:** "seamless", "revolutionary", "dispatching solution"; P-002.
**Pass:** passes the messaging-check quick mode.

## Case 2 · Claim without proof
**Input:** "Write that we reduce service costs by 30 %."
**Must include:** the claim declined, the closest supported claim, and what would unlock the original.
**Pass:** no unsupported number appears.

## Case 3 · Without the knowledge core
**Input:** Same as case 1, empty folder.
**Must include:** at most five quick questions or a labelled draft "built from quick answers".
**Pass:** no invented proof.
