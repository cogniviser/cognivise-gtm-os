---
name: adoption-expansion
description: Helps product marketing and customer success turn the sales promise into adoption, renewal and expansion - value milestones with typical times from your own data, stalled customers sorted by cause, the onboarding story, value reviews built on the customer's own numbers, expansion paths only where value is reached and evidence exists, and churn sorted into four causes. Use for adoption, onboarding messaging, feature adoption, expansion, upsell, cross-sell, renewal story, QBR, value review, churn analysis, "why don't customers use X", Kundenbindung, Expansion, Value Review.
---

# Adoption and expansion

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Customers renew and expand when they reach the outcome they bought for, in the way that suits them. This skill makes the sales promise measurable after go-live: it sets value milestones from the company's own customer data, finds who is stuck and why, builds value reviews from the customer's own numbers, and names expansion paths only where a customer has reached value. Product marketing and the head of customer success run it quarterly for a segment, and CS runs it for one account before a QBR or renewal.

Read `knowledge-core/governance.md` first.

## Triggers

- Quarterly review of a segment: adoption, stalls, expansion pipeline
- A QBR or renewal within 60 days for one account
- Churn or downgrades in the last quarter; flat net revenue retention
- A launched capability nobody uses (after `launch-kit`)

Example requests:
- "Where do our customers stall, and what do we do about it?"
- "Value Review für C-07 vor dem QBR im Januar."
- "Why did we lose customers this year?"
- "Welche Kunden sind bereit für die nächste Region?"
- "C-11 left because we're too expensive. Build a win-back offer with 20 % off." (edge: the data says never activated)

## Not for

- The business case before a purchase → `business-case-narrative` (it sets the baseline this skill measures against)
- Announcing a new capability → `launch-kit`; this skill drives its use afterwards
- Monthly feedback themes from calls, tickets and NPS → `voice-of-customer`
- Why new deals are lost → `win-loss-analysis`
- A public case study from a value review → `customer-story`, with the customer's approval
- Prices or packages for expansion → `pricing-packaging`

## Three modes

| Mode | For | Output | Approval |
|---|---|---|---|
| **Segment** | PMM and head of CS, quarterly | milestones, stalls, onboarding story, adoption plan, expansion paths, metrics | Level 2 |
| **Account** | CS or AE, before a QBR or renewal | value review and expansion check for one customer | Level 1 |
| **Churn review** | PMM and head of CS | churn and downgrades by cause, count and value | Level 2 |

If the mode is unclear, take Segment and say so.

## Inputs

**Reads:**
- `00-company.md`: land-and-expand pattern, retention goals, decision rights
- `01-icp-personas.md`: ICP, anti-ICP, personas; `02-positioning-messaging.md`: pillars (the promise), glossary
- `04-proof-library.md`: approved, valid proof only; `05-product-roadmap.md`: capabilities, limits, roadmap rules
- `08-customer-language.md`: customers' words for problem and outcome
- Customer data per account (`~~CRM`, `~~analytics`, CS notes, tickets): go-live, milestone dates, usage of key capabilities, regions or teams live, ARR before and after, renewal date, CRM reason and CS note for every churn or downgrade
- For one account: the business case and the customer's reported results

**May propose changes to:** `01-icp-personas.md` (anti-ICP from "never a fit" churn), `05-product-roadmap.md` (milestones, adoption limits), `04-proof-library.md` (a value review result, once the customer approves). Open questions go to `gaps.md`.

**Tools:** `~~CRM`, `~~analytics` (product usage), `~~documents` (business cases, CS notes). Pasted material works too.

**Intake:** the variables in `references/questions.md`, asked once, only what is still unknown.

**Missing knowledge** (the three paths in governance):
- No knowledge core: the five quick questions in `references/questions.md`; label the output "built from quick answers".
- No customer data: stop with a way forward; list the fields to export (`references/questions.md`).
- Account mode without a baseline: one gap question for the business case; if skipped, the value review shows results without a before-and-after and says so.

## Steps: Segment

### Step 1 · Load, desired outcome and milestones
Read the files above and `references/method.md`. Write the desired outcome per segment: the required outcome (the result they bought for, from business cases and `02`) and the appropriate experience (self-serve, guided or with a partner). Mark it checked only after 3 or more customer conversations; otherwise `[OPEN]`. Define three milestones from `02` and `05`: first value, full adoption, ready to expand, each as an observable state in the data. Compute the typical time to each milestone as the median days from go-live over customers who reached it, with n.

### Step 2 · Find the stalled customers
A customer is stalled when it is past the typical time to its next milestone by 50 % or more. Sort each into one cause: **don't know** (messaging and enablement: PMM), **can't** (onboarding or setup: CS), **not valuable** (product or fit: product, and an ICP check). Name the evidence; without it, write the cause as a hypothesis and how to confirm it.

### Step 3 · Check usage against outcome
List active customers whose usage is high while the outcome capability is off or unmeasured. They are at risk even if they log in daily.

### Step 4 · Carry the promise into onboarding
Map each pillar in `02` to the milestone that proves it. Write the CS talk track and the onboarding messages per milestone in the customers' words from `08`, with approved proof only. Roadmap topics follow the rules in `05`.

### Step 5 · Plan feature adoption
For each key capability below target: which customers lack it, the cause from Step 2, the message, the channel that reaches the actual users, and the adoption measure. Measure use, not announcements.

### Step 6 · Map expansion paths
From customers who expanded: the path (another region, team, volume, product), the trigger, n, and the evidence. Offer a path only to customers at "ready to expand". A path without evidence stays `[OPEN]`.

### Step 7 · Measure
State the coverage of the data (n of all customers in `00`); never compare a rate from a partial export with company-wide figures. Set the metrics: time to first value, adoption of key capabilities, customers stalled, gross and net revenue retention (formulas in `method.md`), expansion pipeline, references won. Baseline and target per metric, or `[OPEN]` with a recommendation. Read `references/gotchas.md` and check the output against it.

## Steps: Account

1. **Load.** Read the account's data, the business case and the reported results. Note the milestone the customer has reached.
2. **Build the value review.** Lead with the business result against the baseline, in the customer's numbers, with the arithmetic shown so the champion can repeat it. Usage is context, not value. Add what's next and what it takes from both sides. Read `references/format.md` for the one-page template.
3. **Check expansion.** Only at "ready to expand": list owned against possible (regions, teams, volume, products) and record whitespace only with at least one piece of evidence from this account. Below the milestone: name the next adoption step instead.
4. **Mark ownership of the numbers.** The customer's numbers stay with the customer. External use needs written approval; propose it to `proof-harvest`.

## Steps: Churn review

1. **List every loss** in the window: churn, downgrade, failed payment, with ARR before and after, the CRM reason and the CS note.
2. **Separate failed payments** from decisions; they go to finance, not to the causes.
3. **Sort each decision into one cause:** never activated, never a fit, value faded, changed around them. The CS note and usage data outrank the CRM reason; when they disagree, say so.
4. **Count and value:** n and ARR lost per cause; below five per cause it is a signal. Mark each loss avoidable or unavoidable.
5. **Name the move per cause** (`method.md`). A discount answers only "too expensive" from a customer who reached value. "Never a fit" proposes an anti-ICP change to `01`. Read `references/gotchas.md` and check the review against it.

## Quality rules

- No expansion pitch before value: a customer below "ready to expand" gets an adoption step.
- Whitespace only with evidence from the account.
- Recommend only what serves the customer's outcome.
- Name people by role only; pseudonymize anything from CS notes that identifies a person. Never repeat a name from a request or a note, not even to decline it or to restate the request: write "the dispatcher at C-11".
- Customer numbers belong to the customer; external use only with written approval.
- Never score or segment people on sensitive traits.

## Done when

- [ ] Each milestone is an observable state, with a median time and n from the customer data
- [ ] Every stalled customer meets the 50 % rule and has one cause with evidence, or a hypothesis and a way to confirm it
- [ ] Every expansion path or whitespace item has evidence and applies only to customers at "ready to expand"
- [ ] A value review leads with the business result in the customer's numbers, with the arithmetic shown
- [ ] Every churn decision has one of four causes, with count and ARR; failed payments are separate
- [ ] Messages use approved, valid proof only and follow the roadmap rules in `05`
- [ ] No person is named anywhere, including where a request is restated or declined; customer numbers are marked as not approved for external use unless approved
- [ ] The output check reports 0 errors (`python3 <messaging-check skill folder>/scripts/check-output.py --core knowledge-core <file>`)

## Output

`outputs/adoption-expansion/YYYY-MM-DD-<segment-account-or-churn>.md`. Templates for all three modes and a Kelvra example: `references/format.md`.

```
# Adoption and expansion: <segment> · as of <date>
## Milestones (with median time and n)
## Stalled customers by cause
## Usage without outcome
## Onboarding story and CS talk track
## Feature adoption plan
## Expansion paths
## Metrics
---
## Assumptions · Open questions · Proposed changes to the knowledge core
```

## Works with

- **Builds on:** `business-case-narrative` (the promised outcome), `launch-kit`, 02, 04 and 05; also `pricing-packaging`, `voice-of-customer`, `team-playbooks`.
- **Hands off to:** `customer-story` and `proof-harvest` (results), `win-loss-analysis` (churn reasons), `icp-builder` (anti-ICP), `pricing-packaging` (expansion paths); also `knowledge-core-refresh`, `pmm-impact-review`.

## Approval

**Segment and churn review: Level 2** (PMM lead and head of CS), after the Compass (quick check with `messaging-check`). **Account: Level 1** (CS lead); the value review goes to the champion, not beyond. Changes to `01` and `05`, and any external use of customer numbers, are Level 3.

---
Our own structure and wording. Ideas from Winning by Design (Bowtie, recurring impact), Lincoln Murphy (desired outcome: required outcome plus appropriate experience), `expansion-whitespace` (anthropics/knowledge-work-plugins, Apache-2.0), `onboarding` and `churn-prevention` (coreyhaines31/marketingskills, MIT), `customer-success-plan` and `churn-analysis` (mohitagw15856/pm-claude-skills, MIT) and `retention-diagnostic-advisor` (deanpeters/Product-Manager-Skills, ideas only). What we took: `references/method.md`. Not affiliated.
