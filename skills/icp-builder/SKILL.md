---
name: icp-builder
description: Builds 01-icp-personas.md - an ICP drawn from the best customers with CRM evidence, situation and triggers, separate scores for fit and buying readiness, an anti-ICP, a beachhead segment, five buying insights, buying jobs, forces of switching and qualitative personas from buyer interviews. Use for ICP, defining target customers, buyer personas, buying groups, segmentation, ICP scoring or "who is our best customer".
---

# ICP, buying decision and buying group

**Step 1 · Build the knowledge core**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Two questions, two data sources:

- **Who fits best?** From CRM data on the best customers (part A of the template).
- **How and why do they buy?** From interviews with real buyers (parts B and C).

An ICP built from data alone stays flat. Personas built in workshops alone are invented. Together they fill `knowledge-core/01-icp-personas.md`.

Read `knowledge-core/governance.md` first.

## Triggers

- Building the knowledge core, after `customer-research`
- Win rates or retention differ widely between segments
- A new segment, region or product; otherwise a review every six months

## Three modes

- **Validate:** an ICP exists. Rate it on seven dimensions as strong / adequate / weak / missing: specificity, clarity of the pain, triggers and timing, evidence base, segments and motions, use in the CRM, feedback loop. Name the one constraint that limits it most and at most three recommendations.
- **Build:** no usable ICP yet. Parts A–C below.
- **Expand:** a new segment or region. Test whether the existing must-haves still separate the best customers there.

**Evidence threshold.** With fewer than eight comparable best customers, the result is an early customer profile: a set of hypotheses with a test plan, not an ICP.

## Not for

- Choosing target accounts for a quarter → `abm-play`
- Interview guides and transcript analysis → `customer-research`
- Messaging per persona → `positioning-workshop`, `sales-narrative`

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
6. **Score fit and buying readiness separately.** Weight each attribute by what it actually predicts: how many customers have it and how much it lifts the win rate, not what we wish were true. Set exclusion rules, the activate / nurture / watch / disqualify matrix and tiers with thresholds. Hand the scores to RevOps as CRM fields with clear definitions, so routing and reporting use the same ICP.
7. **Anti-ICP with an alternative.** Who buys but doesn't succeed? Evidence from data, and a recommendation for what these prospects should do instead.
8. **The good-fit no-decision group.** Accounts that matched the ICP and still did nothing. What did they have in common? Often this group shows the anxiety, habit or missing trigger the ICP must account for.
9. **Overlap with competitors' ICPs.** Where do the main competitors' best-fit customers overlap with ours, and where not? The segments without overlap are the easiest to defend.
10. **Choose the beachhead.** The narrowest segment where we can dominate, with customers referencing each other, aligned with "where to play" in 00.

### Part B · How they buy

11. **State the buying decision** we want to influence, specifically.
12. **Five insights** condensed from the interviews: priority initiative, success factors, perceived barriers, decision criteria, buyer's journey. Each with verbatim evidence.
13. **Map the buying jobs:** problem identification, solution exploration, requirements building, supplier selection, validation, consensus creation. Per job: who is involved, sources, our asset, the gap.
14. **Forces of switching and the default** from `customer-research`, completed where needed.
15. **Formal steps** in the buying process: IT security questionnaire, data processing agreement, works council where relevant, procurement, tender thresholds, budget cycle.

### Part C · Who in the buying group needs what

16. **Identify roles with different buying insights** (usually 3–5). Two roles with the same insights are one persona.
17. **Persona profile** per role, following the template: trigger, success, barriers, criteria, role in the journey, skepticism profile, champion potential, sources, language bank, objections, needs per buying job, a scene from their day.
18. **Check with sales:** 45 minutes, three reps. Ask: "Do you recognize your last five deals? What's missing?"

## Mode: ongoing refinement

When new call transcripts, win/loss results or campaign numbers arrive:

1. Extract signals: ICP attributes, triggers, criteria, objections, customer language.
2. Compare with 01: confirms, contradicts, new.
3. Update the hypotheses table in part D (testing / confirmed / rejected).
4. Output them as "Proposed changes to the knowledge core". Never write into 01 directly.

## Quality rules

- Write every conclusion as fact (with source), hypothesis or unknown. Never infer:
  - buying intent from a download or a page view alone
  - a problem from the industry alone
  - sponsorship from a job title
  - urgency from one signal alone
  - budget or timeline without confirmation
  - dissatisfaction with the current vendor from the outside
- Every ICP attribute has a metric, n and a source ("win rate 42% vs. 21% overall, CRM 2025–2026, n = 64").
- Confidence per statement: E (data or ≥ 5 interviews), I (2–4 interviews, small sample), A (assumption). n < 15 per segment is at most I.
- **Personas without interviews are assumptions** and are labeled as such, never presented as finished.
- No fictional names, photos or hobbies. Roles and insights, not biographies.
- Customer language verbatim, short, without names. Personal data only in aggregate.
- Write exclusion rules and the anti-ICP fairly. They are a recommendation, not a judgment.
- Never use sensitive traits (health, finances, politics, religion and the like) as attributes.

## Done when

- [ ] Mode stated; in validate mode, seven ratings, the one constraint, at most three recommendations
- [ ] 3–5 must-have attributes, each with metric, n and source; weights from win-rate lift
- [ ] Fit and readiness scored separately; anti-ICP and the good-fit no-decision group analysed
- [ ] Every conclusion labelled fact / hypothesis / unknown; nothing from the "never infer" list
- [ ] Personas with interview evidence, or labelled as assumptions with a test plan

## Output

Draft in `outputs/knowledge-core-setup/YYYY-MM-DD-01-icp.md` following the template (parts A–D), plus:

- attribute analysis (a table of all tested attributes with metrics)
- a list of assumptions with a plan to test them (whom to interview, which data is missing)

## Works with

- **Builds on:** `customer-research`, the CRM and `win-loss-analysis`; 00 for where to play; also `adoption-expansion`, `knowledge-core-setup`.
- **Hands off to:** `positioning-workshop`, `abm-play` (selection and signals), `deal-coach` and `sales-narrative` (buying group), `persona-message-test` (personas), RevOps (scoring in the CRM); also `pricing-packaging`, `ai-visibility-audit`, `gtm-strategy`.

## Approval

**Level 3:** PMM lead with the head of sales; personas also checked by two reps. Run the Compass first (quick check with `messaging-check`).

---
Inspired by: Adele Revella's "5 Rings of Buying Insight" as publicly described (Buyer Persona Institute; the term is the institute's trademark); Gartner's six buying jobs as publicly described; April Dunford's idea that the best customers are those who care most about our distinctive value; Geoffrey Moore's beachhead segment ("Crossing the Chasm"). Skills: `ideal-customer-profile` (phuryn/pm-skills, MIT); `icp-builder` (openclaudia/openclaudia-skills, MIT); `icp-scoring` and `icp-targeting-tiers` (LeadMagic/gtm-skills, MIT) for exclusion rules, language bank, champion traits and weights by win-rate lift; `icp-builder` and `icp-fit-and-buying-readiness` (swan-gtm/gtm-skills, MIT) for the validation dimensions, the evidence threshold, the "never infer" list and the no-decision group. The ideas of scoring fit and readiness separately (`positioning-icp`, chadboyda/agent-gtm-skills) and of feeding call and campaign insights back (`context-building`, extruct-ai/gtm-skills) come from repositories without a stated license, so they are used as ideas only; no text was taken. Not affiliated with the people or organizations named.
