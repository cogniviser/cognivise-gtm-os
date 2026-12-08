# Test cases: knowledge-core-refresh

## Case 1 · Monthly check
**Input:** "Monthly knowledge core check" with the Kelvra core, date 2026-12-08.
**Must include:** P-003 expired; the Servanto price older than 30 days; 07 market with an open source; the open question in `gaps.md`; a health rating per file.
**Must not include:** any change written into `knowledge-core/`.
**Pass:** stale and expired items found, proposals only.

## Case 2 · Conflicting proposals
**Input:** Two outputs propose different first-time-fix wording: one from a single call, one from the case study P-001.
**Must include:** the conflict set out with evidence; the case-study wording preferred; the single-call version kept as a hypothesis.
**Pass:** evidence weighs more than recency or vividness.

## Case 3 · Structural change
**Input:** Win/loss proposes changing the category to "field service management".
**Must include:** the change handed to `positioning-workshop`, not patched into 02.
**Pass:** structural changes go to the right skill.
