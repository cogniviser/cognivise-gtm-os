---
name: abm-play
description: Plans an account-based play for B2B software - account selection by ICP and signals, a buying group map, a story per persona and a coordinated sequence of automated and personal touches between marketing and sales. Use for ABM, account-based marketing, target accounts, a new-logo account plan, multi-threading or an outbound play.
---

# ABM play

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

An ABM play tells one buying group the same story from several directions, with the right entry point for each role, and combines automated touches with personal conversations.

Read `knowledge-core/governance.md` first.

## Triggers

- Quarterly new-business planning, tier 1 accounts
- A signal at a target account (job ad, leadership change, funding, regulation, switching from a competitor)
- A deal stalls because only one contact is involved

## Not for

- Defining the ICP or scoring the whole market → `icp-builder`
- One open deal → `deal-coach`
- Writing the individual messages → `content-writer`

## Inputs

- `01-icp-personas.md` (ICP, anti-ICP, buying group, triggers)
- CRM: accounts, contacts, history; signals from tools (e.g. intent data) with source and date
- The core story, `sales-narrative`, `story-bank`, `04-proof-library.md`
- `07-market.md`, section "Regional buying specifics", for outreach rules, language and the right entry point per region

## Steps

1. **Choose the accounts.** Score fit and readiness separately: ICP fit (1–5) from 01, and signal strength (1–5) plus access (1–5). Plot fit against readiness and state the cutoff you used. High fit and low readiness is a nurture list, not a tier 1 play. Tiers: 1:1 (up to 10), 1:few (up to 50), 1:many. **Match the tiers to capacity:** how many accounts can the named AEs, SDRs and marketers actually work this quarter?
2. **Evidence the signal.** Per account: which signal, source, date, hypothesis, what it means. No signal, no tier 1. Signals decay: a job ad from last week beats an intent spike from last quarter. Set an expiry per signal type (for example 30 days for intent data, 90 days for a leadership change). Write each conclusion as fact (source), hypothesis or unknown. Never infer:
   - intent from a download or page view alone
   - a problem from the industry alone
   - sponsorship from a job title
   - budget or timeline without confirmation
3. **Map the buying group.** Roles from 01: decision maker, champion, user, IT, procurement, influencer. Known contacts, gaps, ways in.
4. **A story per role.** Same core, different entry: which default hurts this role? Which number counts? Which story from the story bank fits?
5. **Build the sequence.** 4–6 weeks, roles in parallel. Per step: channel, sender (marketing, AE, SDR, executive, partner), automated or personal, content, goal. Personal contact where trust is built; automation where it scales relevance.
6. **Define the handoffs.** Which signal triggers which next step, who owns it, within what time window.
7. **Measure accounts, not leads.** Set a baseline before the play. Track per tier: accounts reached, accounts engaged, **accounts with two or more roles engaged** (the buying group is moving), meetings, pipeline from target accounts, win rate, deal size and cycle length against the baseline. Never judge an ABM play on MQLs.

## Quality rules

- Personalize only with real, public, evidenced observations. Invent nothing.
- Respect privacy and marketing law (e.g. GDPR and local unfair-competition rules): clarify the legal basis for outreach and data use, honor opt-outs, no private data.
- Don't disparage competitors in outreach.
- Every message must be useful even if nobody replies.
- Never target, score or personalize on sensitive traits (health, finances, politics, religion and the like).
- Anonymize account names before searching outside with external tools.

## Done when

- [ ] Fit and readiness scored separately; cutoff stated; tiers match named capacity
- [ ] Every tier 1 account has a dated signal, its expiry and fact / hypothesis / unknown
- [ ] Buying group map with gaps and ways in
- [ ] Story per role with proof IDs; sequence with owner per step
- [ ] Baseline and account-level metrics defined

## Output

`outputs/abm-play/YYYY-MM-DD-<tier-or-account>.md`: account list with scoring and signals, buying group map, story matrix, sequence, handoffs, measurement plan.

## Works with

- **Builds on:** `icp-builder` (fit and signals), 07, `strategic-narrative`, `story-bank` and `sales-narrative`; also `market-moment-campaign`, `customer-language-bank`, `gtm-strategy`.
- **Hands off to:** `content-writer` (messages), `messaging-check`, `deal-coach` once meetings happen.

## Approval

**Level 2 for the play design; individual messages inside an approved play are level 0.** Run the Compass first (quick check with `messaging-check`). Head of sales, head of marketing, PMM lead; data protection for new data sources.

---
Inspired by the skills `account-plan`, `stakeholder-map` and `account-tiering` (anthropics/knowledge-work-plugins, Apache-2.0) and `prospecting` (coreyhaines31/marketingskills, MIT), `abm-strategy` and `signal-scoring` (LeadMagic/gtm-skills: signal decay), `abm-measurement-framework` and `icp-fit-and-buying-readiness` (swan-gtm/gtm-skills, MIT: account-level metrics, what not to infer), and by the publicly described combination of automated and personal touchpoints for which Robin Karakash received a GTM10 Award in 2025. Our own wording. Not affiliated with the people named.
