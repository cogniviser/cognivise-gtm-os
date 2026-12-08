---
name: product-intake
description: Builds 05-product-roadmap.md from product documentation, release notes, the integration list and the roadmap - including rules for what may be said externally or in a deal. Use to capture product knowledge, a feature overview, integrations or how to communicate the roadmap.
---

# Capture product knowledge

Read `knowledge-core/governance.md` first.

## Triggers

- Building the knowledge core
- Every quarter, after the release notes, and before any tier 1 launch
- The roadmap or its communication rules change

## Inputs

- Product documentation, help center, release notes or changelog for the last 12 months
- Integrations page, security and compliance page (certifications, data locations)
- Internal roadmap (provided by the product team only)
- Template: `knowledge-core/05-product-roadmap.md`

## Steps

1. **List the core capabilities:** what each solves and for which persona. Translate capabilities into benefits, but name the capability itself correctly.
2. **Mark differentiation provisionally** (yes / no / parity). Final only after `competitor-profile`.
3. **Integrations** with type (native, API, partner) and status.
4. **Release history** from the changelog: date, release, estimated launch tier.
5. **Roadmap with a communication rule** per topic: may it be named externally? in a deal? only under NDA? The product team sets the rule, not the agent.

## Quality rules

- No capability goes in unless documentation or release notes prove it.
- Roadmap topics without a communication rule count as "not to be named".

## Output

Draft in `outputs/knowledge-core-setup/YYYY-MM-DD-05-product.md`, plus a list of open questions for the product team.

## Approval

**Level 3:** product owner (content) and PMM lead (what may be communicated). Run the Compass first (quick check with `messaging-check`).
