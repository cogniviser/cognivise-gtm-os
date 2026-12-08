---
name: product-intake
description: Builds 05-product-roadmap.md from product documentation, release notes, the integration list and the roadmap - including rules for what may be said externally or in a deal. Use to capture product knowledge, a feature overview, integrations or how to communicate the roadmap.
---

# Capture product knowledge

**Step 1 · Build the knowledge core**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Read `knowledge-core/governance.md` first.

## Triggers

- Building the knowledge core
- Every quarter, after the release notes, and before any tier 1 launch
- The roadmap or its communication rules change

## Not for

- Planning the launch of a release → `launch-kit`
- Deciding what is differentiating → `positioning-workshop` and `competitor-profile`

## Inputs

- Product documentation, help center, release notes or changelog for the last 12 months
- Integrations page, security and compliance page (certifications, data locations)
- Internal roadmap (provided by the product team only)
- Template: `knowledge-core/05-product-roadmap.md`

## Steps

1. **List the core capabilities:** what each solves and for which persona. Translate capabilities into benefits, but name the capability itself correctly. Use one row per capability: capability → job it gets done → benefit → persona → proof (proof ID or `[OPEN]`).
2. **Mark differentiation provisionally** (yes / no / parity). Final only after `competitor-profile`.
3. **Integrations** with type (native, API, partner) and status.
4. **Release history** from the changelog: date, release, estimated launch tier.
5. **Roadmap with a communication rule** per topic: may it be named externally? in a deal? only under NDA? The product team sets the rule, not the agent.
6. **Security, compliance and AI claims:** list certifications with issuer and validity, data locations and sub-processors, and for AI capabilities what the model does, which data it uses and where a human decides. These claims go to legal or the security owner before they count as approved.
7. **Limits and parity, honestly:** what the product doesn't do, and where it only matches the alternatives. Sales needs this as much as the strengths.

## Quality rules

- No capability goes in unless documentation or release notes prove it.
- Roadmap topics without a communication rule count as "not to be named".
- Certifications and security claims only with a valid certificate or a named owner's approval; expired ones are marked, not deleted.

## Done when

- [ ] Every capability proven by documentation or release notes, with job, benefit, persona
- [ ] Every roadmap topic has a communication rule set by the product team
- [ ] Security, compliance and AI claims with issuer, validity and an owner's approval
- [ ] Limits and parity listed honestly

## Output

Draft in `outputs/knowledge-core-setup/YYYY-MM-DD-05-product.md`, plus a list of open questions for the product team.

## Works with

- **Builds on:** product documentation and the product team; 00 for the portfolio; also `knowledge-core-setup`.
- **Hands off to:** `launch-kit`, `pricing-packaging`, `deal-coach`, `sales-qa` and `analyst-radar` (what may be said about the roadmap); `competitor-profile` confirms differentiation; also `analyst-briefing`, `analyst-evaluation`.

## Approval

**Level 3:** product owner (content) and PMM lead (what may be communicated). Run the Compass first (quick check with `messaging-check`).
