---
name: icp-builder
description: Builds 01-icp-personas.md - an ICP drawn from the best customers with CRM evidence, situation and triggers, separate scores for fit and buying readiness, an anti-ICP, a beachhead segment, five buying insights, buying jobs, forces of switching and qualitative personas from buyer interviews. Use for ICP, defining target customers, buyer personas, buying groups, segmentation, ICP scoring or "who is our best customer".
---

# ICP, buying decision and buying group

Two questions, two data sources:

- **Who fits best?** From CRM data on the best customers (part A of the template).
- **How and why do they buy?** From interviews with real buyers (parts B and C).

An ICP built from data alone stays flat. Personas built in workshops alone are invented. Together they fill `knowledge-core/01-icp-personas.md`.

Read `knowledge-core/governance.md` first.

## Triggers

- Building the knowledge core, after `customer-research`
- Win rates or retention differ widely between segments
- A new segment, region or product; otherwise a review every six months

## Inputs

- CRM export for 12–24 months: won, lost, "no decision" and churned deals with industry, size, region, source, deal size, cycle length, competitor and loss reason; existing customers with revenue, expansion, cancellation and support load
- The synthesis from `customer-research` and at least 6–10 buyer interviews (guide: [references/buyer-interview.md](references/buyer-interview.md))
- Win/loss results, call transcripts, signals from outbound tests
- `00-company.md` (strategy: where we play and where we deliberately don't)

## Steps

### Part A · Who fits

1. **Define "best customers"** before analyzing data: fast close, fast first value, expansion, no churn, willing to be a reference, normal support load. Not revenue alone.
2. **Name the top ten.** Sales, CS and marketing each name 5–10 customers; match the overlap against the metrics. Per customer: why, trigger, what they share.
3. **Test attributes.** Compare 20–40 candidates (industry, size, systems, maturity, organization, ownership, growth) against win rate, cycle and retention. Keep what clearly separates the best. Target: **3–5 observable must-have attributes**.
4. **Describe the situation**, not only firmographics: what situation is a company in when we are especially valuable?
5. **Triggers and signals.** What preceded the purchases? For each trigger: how to see it from outside, with which tool, in which time window.
6. **Score fit and buying readiness separately.** Set exclusion rules, the activate / nurture / watch / disqualify matrix and tiers with thresholds. Hand the scores to RevOps as CRM fields with clear definitions, so routing and reporting use the same ICP.
7. **Anti-ICP with an alternative.** Who buys but doesn't succeed? Evidence from data, and a recommendation for what these prospects should do instead.
8. **Choose the beachhead.** The narrowest segment where we can dominate, with customers referencing each other, aligned with "where to play" in 00.

### Part B · How they buy

9. **State the buying decision** we want to influence, specifically.
10. **Five insights** condensed from the interviews: priority initiative, success factors, perceived barriers, decision criteria, buyer's journey. Each with verbatim evidence.
11. **Map the buying jobs:** problem identification, solution exploration, requirements building, supplier selection, validation, consensus creation. Per job: who is involved, sources, our asset, the gap.
12. **Forces of switching and the default** from `customer-research`, completed where needed.
13. **Formal steps** in the buying process: IT security questionnaire, data processing agreement, works council where relevant, procurement, tender thresholds, budget cycle.

### Part C · Who in the buying group needs what

14. **Identify roles with different buying insights** (usually 3–5). Two roles with the same insights are one persona.
15. **Persona profile** per role, following the template: trigger, success, barriers, criteria, role in the journey, skepticism profile, champion potential, sources, language bank, objections, needs per buying job, a scene from their day.
16. **Check with sales:** 45 minutes, three reps. Ask: "Do you recognize your last five deals? What's missing?"

## Mode: ongoing refinement

When new call transcripts, win/loss results or campaign numbers arrive:

1. Extract signals: ICP attributes, triggers, criteria, objections, customer language.
2. Compare with 01: confirms, contradicts, new.
3. Update the hypotheses table in part D (testing / confirmed / rejected).
4. Output them as "Proposed changes to the knowledge core". Never write into 01 directly.

## Quality rules

- Every ICP attribute has a metric, n and a source ("win rate 42% vs. 21% overall, CRM 2025–2026, n = 64").
- Confidence per statement: E (data or ≥ 5 interviews), I (2–4 interviews, small sample), A (assumption). n < 15 per segment is at most I.
- **Personas without interviews are assumptions** and are labeled as such, never presented as finished.
- No fictional names, photos or hobbies. Roles and insights, not biographies.
- Customer language verbatim, short, without names. Personal data only in aggregate.
- Write exclusion rules and the anti-ICP fairly. They are a recommendation, not a judgment.

## Output

Draft in `outputs/knowledge-core-setup/YYYY-MM-DD-01-icp.md` following the template (parts A–D), plus:

- attribute analysis (a table of all tested attributes with metrics)
- a list of assumptions with a plan to test them (whom to interview, which data is missing)

## Works with

- **Builds on:** `customer-research`, the CRM and `win-loss-analysis`; 00 for where to play; also `adoption-expansion`, `knowledge-core-setup`.
- **Hands off to:** `positioning-workshop`, `abm-play` (selection and signals), `deal-coach` and `sales-narrative` (buying group), `persona-message-test` (personas), RevOps (scoring in the CRM).

## Approval

**Level 3:** PMM lead with the head of sales; personas also checked by two reps. Run the Compass first (quick check with `messaging-check`).

---
Inspired by: Adele Revella's "5 Rings of Buying Insight" as publicly described (Buyer Persona Institute; the term is the institute's trademark); Gartner's six buying jobs as publicly described; April Dunford's idea that the best customers are those who care most about our distinctive value; Geoffrey Moore's beachhead segment ("Crossing the Chasm"). Skills: `ideal-customer-profile` (phuryn/pm-skills, MIT); `icp-builder` (openclaudia/openclaudia-skills, MIT); `icp-scoring` and `icp-targeting-tiers` (LeadMagic/gtm-skills, MIT) for exclusion rules, language bank and champion traits. The ideas of scoring fit and readiness separately (`positioning-icp`, chadboyda/agent-gtm-skills) and of feeding call and campaign insights back (`context-building`, extruct-ai/gtm-skills) come from repositories without a stated license, so they are used as ideas only; no text was taken. Not affiliated with the people or organizations named.
