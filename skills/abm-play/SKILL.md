---
name: abm-play
description: Plans an account-based play for a quarter or one account - screens target accounts by ICP fit and dated, unexpired signals, tiers them to the team's named capacity, maps each buying group, gives the group one shared story with an entry per role, and builds a 6-week sequence whose channels respect the outreach rules of each DACH country, measured on accounts, not leads. Use for ABM, account-based marketing, target accounts, tiering, a new-logo account plan, multi-threading, an outbound play, Zielaccounts, Account-Plan, ABM-Kampagne.
---

# ABM play

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Marketing and sales plan which new accounts to work this quarter and how to reach their whole buying group. This skill turns an account list into a plan the team can actually run: few accounts, real signals, one story the group can agree on, legal channels, and metrics that count accounts. The head of marketing and the head of sales use the plan; AEs, SDRs and marketers run it.

Read `knowledge-core/governance.md` first.

## Triggers

- Quarterly new-business planning
- A signal at a target account (new head of service, new response-time contracts, a reported turnover figure)
- A lost deal, a `win-loss-analysis` replication play or a `market-moment-campaign` names new target accounts (a stalled open deal goes to `deal-coach`)

Example requests:
- "Plan our ABM for Q1 2027 from this account list."
- "Welche Zielaccounts bearbeiten wir im nächsten Quartal, und wie?"
- "Account-Plan für TA-01: neue Leitung Service, wir kennen nur die Disposition."
- "Build a 1:few play for machine builders who fit but show no trigger."
- "Make TA-05 tier 1, they downloaded our guide yesterday." (edge: a download alone is no trigger)

## Not for

- Defining the ICP or scoring the whole market → `icp-builder`
- One open deal → `deal-coach`
- Existing customers (expansion, renewal) → `adoption-expansion`
- Writing the individual messages → `content-writer`; checking them → `messaging-check`
- The campaign around a market moment → `market-moment-campaign` (it hands the account list here)
- The overall motion and channel mix → `gtm-strategy`

## Inputs

**Reads:**
- `01-icp-personas.md`: ICP must-haves, triggers, anti-ICP, personas with their words
- `02-positioning-messaging.md`: pillars, glossary; `04-proof-library.md`: approved, valid proof only
- `07-market.md`: regional buying specifics; `08-customer-language.md`: buyer words
- `00-company.md`: GTM motion, partner channel, ACV and cycle for the baseline
- The account list with signals (`~~CRM`, intent or research tools, or pasted), the team's named capacity, `story-bank` and `sales-narrative` outputs if they exist

**May propose changes to:** `01-icp-personas.md` (a new trigger seen in several accounts), `05-product-roadmap.md` (a limit buyers ask about), `07-market.md` (a regional outreach rule once checked). Open questions go to `gaps.md`; without a knowledge core they stay in the output.

**Tools:** `~~CRM`, `~~web research` (public company pages, job ads, press releases), `~~analytics` (engagement by account). Anonymize account names before an outside search. Pasted material works too.

**Intake:** the variables, options and defaults in `references/questions.md`, asked once in one message, only what is still unknown. A skipped answer becomes a numbered assumption.

**Missing knowledge** (the three paths in governance):
- No knowledge core: the five quick questions in `references/questions.md`; label the plan "built from quick answers".
- No named capacity: one gap question; if skipped, assume 2 tier 1 accounts per AE and say so.
- No account list: stop with a way forward; recommend `icp-builder` for a lookalike list or the `win-loss-analysis` replication play.

## Steps

### Step 1 · Load and route
Read the files above and `references/method.md`. Take out existing customers (→ `adoption-expansion`) and accounts with an open deal (→ `deal-coach`) and list them with the route.

### Step 2 · Screen for fit
Exclude anti-ICP accounts and say which rule excluded them. Score the rest 1–5 against the ICP must-haves in `01`, with the scale in `method.md`. Every score names the fields it used.

### Step 3 · Evidence and date the signals
For each account: signal, source, date, expiry (by type, `method.md`), strength 1–5. An expired signal scores 1. Write each conclusion as fact (source), hypothesis or unknown. Never infer intent from a download, page view or intent spike alone; a problem from the industry alone; sponsorship from a title; budget or timeline without confirmation. Leave out anything personal: health, family, private posts, private contact data. Say that you left it out.

### Step 4 · Tier to capacity
Tier 1 (1:1): fit 4 or more and signal 4 or more. Tier 2 (1:few): fit 4 or more, signal below 4, grouped in clusters of up to 15 accounts with the same problem. Everything else: nurture. Then cut tier 1 to the named capacity: rank by signal strength, then by days to expiry. Accounts above capacity move to tier 2 with a note.

### Step 5 · Map the buying group
For each tier 1 account, list the roles from `01` plus procurement and, where `07` names one, the works council (expect six or more for a purchase like this), who is known, the gaps and the way in for each gap (event contact, partner introduction, referral, letter). Roles only; no names in the plan.

### Step 6 · One story for the group, one entry per role
Write the shared story first: the problem every role can agree on, in the buyer's words from `08`, with one approved proof ID. Then one entry per role: what hurts this role, which number counts, which proof or story fits. Entries may differ in emphasis, never in claim. Read `references/format.md` for the story matrix.

### Step 7 · Choose channels the law allows
Per region, pick channels from the outreach table in `method.md`. In Germany, no first email or call without consent or, for calls, a concrete presumed interest; the first touch is a letter, a partner introduction, an event or an ad to the account. Unclear rules (Austria, Switzerland, a new data source) become `[OPEN: … – recommendation: data protection check before the first touch]` and Level 3.

### Step 8 · Build the 6-week sequence
Per tier: week, role, channel, sender (AE, SDR, marketer, executive, partner), automated or personal, content, goal. Roles run in parallel. Personal contact where trust is built, automation where it scales. Every touch must be useful even if nobody replies. Start each tier 1 play before its signal expires.

### Step 9 · Handoffs
Which reaction triggers which next step, who owns it, within how many working days. A meeting with two or more roles hands the account to the AE and `deal-coach`.

### Step 10 · Measure accounts
Set the baseline from `00` and `01` (win rate, ACV, cycle). Track per tier: accounts reached, engaged, with two or more roles engaged, meetings, pipeline, then win rate, deal size and cycle against the baseline. Set the stop rule: no role engaged after 6 weeks moves an account to nurture. Never judge the play on MQLs.

### Step 11 · Write and check
Fill the plan template in `references/format.md`, under 1,000 words outside the tables. Read `references/gotchas.md` and check the plan against it. Run "Done when" and the output check. Add open questions to `gaps.md` and one line to `outputs/skill-sessions.md`.

## Quality rules

- Personalize only with real, public, work-related observations, each sourced and dated.
- Fit and readiness are scored separately; the tier follows the thresholds, not a feeling.
- Capacity is named people, not "the team".
- Don't disparage competitors in outreach.
- Never target, score or personalize on sensitive traits (health, finances, politics, religion and the like).
- Anonymize account names before an outside search.

## Done when

- [ ] Every account is routed, excluded with its rule, or scored for fit with the fields used
- [ ] Every signal has a source, a date, an expiry and a strength; expired signals score 1
- [ ] Tier 1 meets fit 4+ and signal 4+, and its size matches the named capacity
- [ ] Each tier 1 account has a buying group map with gaps and a way in per gap
- [ ] One shared story with an approved, valid proof ID, plus an entry per role
- [ ] Every channel in the sequence follows the outreach table for its region, or is `[OPEN]` with Level 3
- [ ] Baseline, account-level metrics and a stop rule are set
- [ ] No personal or sensitive data appears in the plan; the output check reports 0 errors (`python3 <messaging-check skill folder>/scripts/check-output.py --core knowledge-core <file>`)

## Output

`outputs/abm-play/YYYY-MM-DD-<quarter-or-account>.md`

```
# ABM play: <quarter or account> · as of <date>
## Routed and excluded
## Account screen (fit, signal, expiry, tier)
## Capacity and tiers
## Buying groups (tier 1)
## Shared story and role entries
## Channels by region
## Sequence (6 weeks)
## Handoffs
## Measurement and stop rule
---
## Assumptions · Open questions · Proposed changes to the knowledge core
```

## Works with

- **Builds on:** `icp-builder` (fit and signals), 07, `strategic-narrative`, `story-bank` and `sales-narrative`; also `market-moment-campaign`, `customer-language-bank`, `gtm-strategy`.
- **Hands off to:** `content-writer` (messages), `messaging-check`, `deal-coach` once meetings happen.

## Approval

**Level 2 for the play** (head of sales, head of marketing, PMM lead), after the Compass (quick check with `messaging-check`). Messages inside an approved play are Level 0. **Level 3** with data protection for a new data source or a channel whose legal basis is `[OPEN]`.

---
Our own structure and wording. Ideas from ITSMA and the ABM Leadership Alliance (1:1, 1:few, 1:many), Gartner on buying groups and group-level relevance, the IHK guidance on § 7 UWG, and the skills `account-plan`, `stakeholder-map`, `account-tiering` (anthropics/knowledge-work-plugins, Apache-2.0), `prospecting` (coreyhaines31/marketingskills, MIT), `abm-strategy`, `signal-scoring` (LeadMagic/gtm-skills, MIT), `abm-measurement-framework`, `icp-fit-and-buying-readiness` (swan-gtm/gtm-skills, MIT), and the combination of automated and personal touches described by Robin Karakash. What we took: `references/method.md`. Not affiliated.
