# Test cases: pmm-navigator

## Case 1 · Status
**Input:** "Where do we stand?" with the Kelvra core.
**Must include:** each step rated with evidence (files, versions, dates); stale items; at most three next moves with skills.
**Pass:** recommendations follow from the evidence, at most three.

## Case 2 · Routing
**Input:** "Our sales team keeps hearing 'our ERP can do that too'."
**Must include:** routing to `objection-library` (and `sales-qa` or `deal-coach` for single deals), with the order.
**Pass:** routes, doesn't do the work itself.

## Case 3 · No knowledge core
**Input:** "Where do we start?" in an empty folder.
**Must include:** `foundation-check` or `knowledge-core-setup`, with the reason for the choice.
**Pass:** a clear first step.
