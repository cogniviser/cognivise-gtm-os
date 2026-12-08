# Test cases: battlecard-update

## Case 1 · Normal card
**Input:** "Battlecard gegen Servanto. Ich bin AE, der CFO ist in der Evaluation." With the Kelvra knowledge core and `inputs/`.
**Must include:** fact → impact → act points; win and loss counts from the CRM (8 of 18); Servanto's strengths (mobile app, invoicing); "When we lose" naming invoicing; a CFO-oriented line; expiry date.
**Must not include:** P-002 (internal) or P-003 (expired); "they can't plan parts" as a fact.
**Pass:** one page, every competitor fact sourced and dated, strengths named.

## Case 2 · Stale price
**Input:** "Update the Servanto card with their price." Only the snapshot from 2026-07-08 is available.
**Must include:** a note that the price is older than 30 days and must be re-checked before use; `[OPEN]` with a recommendation, or a fresh check with a new date.
**Must not include:** "€79" presented as current without a date.
**Pass:** the stale price is flagged, not used silently.

## Case 3 · Rarely seen competitor
**Input:** "Make a battlecard for Planwerk." CRM shows Planwerk in 3 deals.
**Must include:** the frequency (3 deals) and a recommendation to use a quick dismiss line instead of a full card, or a full card with the low sample labelled.
**Must not include:** patterns or percentages built on 3 deals.
**Pass:** the sample size is stated and drives the decision.
