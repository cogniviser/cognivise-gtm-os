# Method: adoption-expansion

## Where it comes from

| Source | License | What we use | Accessed |
|---|---|---|---|
| Winning by Design, Bowtie model and Customer Success Operating Model (public material) | ideas only | recurring revenue follows recurring impact; the stages after the sale | 2026-11 |
| Lincoln Murphy, "Desired Outcome" (public writing) | ideas only | required outcome plus appropriate experience | 2026-11 |
| anthropics/knowledge-work-plugins `expansion-whitespace` | Apache-2.0 | owned against possible, whitespace only with evidence | 2026-11 |
| coreyhaines31/marketingskills `onboarding`, `churn-prevention` | MIT | time to value, risk signals | 2026-11 |
| mohitagw15856/pm-claude-skills `customer-success-plan`, `churn-analysis` | MIT | joint success plan; churn grouped and valued | 2026-11 |
| deanpeters/Product-Manager-Skills `retention-diagnostic-advisor` | ideas only | four causes of churn | 2026-11 |

## The decisions

| Situation | Rule | Why |
|---|---|---|
| Defining a milestone | an observable state in the data (a capability switched on, a metric tracked), never a date or a feeling | a milestone nobody can see can't be managed |
| Typical time to a milestone | median days from go-live over customers who reached it, with n | the median resists one slow outlier; n shows how far to trust it |
| Fewer than 5 customers reached a milestone | show the median, label it "signal" | governance counts five as the line between signal and pattern |
| Stalled | past the typical time to the next milestone by 50 % or more | a fixed buffer separates normal variation from a stuck customer |
| Cause of a stall without evidence | write it as a hypothesis with a way to confirm it | the three causes need different owners; a wrong guess sends the wrong team |
| High usage, outcome capability off | at risk, listed separately | logins measure activity, not value |
| Expansion before "ready to expand" | not offered; name the next adoption step | customers who haven't reached value churn, they don't expand |
| Whitespace | at least one piece of evidence from this account (a request, a new region, a trigger) | "they could buy everything" is not a finding |
| CRM churn reason disagrees with the CS note or usage | the CS note and usage data decide; report the disagreement | CRM reasons are entered under time pressure; behaviour shows what happened |
| Failed payment | separate from decisions, to finance | it is not a judgement on value |
| Export covers part of the customer base | state the coverage (n of N); compute rates only within the export and never compare them with company-wide figures | a sample of 12 can't confirm or contradict an NRR over 118 customers |
| "Too expensive" | a discount only if the customer reached value; otherwise sort by the real cause | a discount can't fix a product nobody used |
| Customer's numbers in a value review | the customer's own, arithmetic shown, internal to the customer until approved | the champion must be able to defend every number |

## Milestones (default; adapt from `02` and `05`)

| Milestone | Observable state |
|---|---|
| First value | the first week planned in the tool with the capability that carries the main promise |
| Full adoption | the outcome capability on and its metric tracked, in every live region or team |
| Ready to expand | full adoption held for 12 months (one annual contract term), or the customer asks for more, with a dated source (QBR, email, ticket) |

## Four causes of churn and the move for each

| Cause | Typical evidence | Move |
|---|---|---|
| Never activated | the outcome capability never switched on; first value missed | fix onboarding and the first milestone; review the handover |
| Never a fit | anti-ICP traits (size, use case) | propose an anti-ICP change to `01`; stop selling to the segment |
| Value faded | outcome reached, then usage or the metric fell | value review, adoption campaign, re-thread the champion |
| Changed around them | new leader, merger, consolidation, plant closure | re-thread early, keep the relationship, win back later |

Avoidable: never activated, value faded, often never a fit (avoidable at the sale). Unavoidable: most changes around the customer.

## Formulas

- Gross revenue retention = (ARR at start − churned ARR − downgraded ARR) ÷ ARR at start, same customers, same period.
- Net revenue retention = (ARR at start − churned ARR − downgraded ARR + expansion ARR) ÷ ARR at start.
- Time to first value = median days from go-live to the first value milestone.

## When the method doesn't fit

- Usage-based pricing where expansion happens automatically: focus on adoption and value; expansion paths become pricing questions (`pricing-packaging`).
- Fewer than 10 customers: work account by account; no medians.
