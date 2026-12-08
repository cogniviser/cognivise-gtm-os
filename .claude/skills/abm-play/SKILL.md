---
name: abm-play
description: Plans an account-based play for B2B software - account selection by ICP and signals, a buying group map, a story per persona and a coordinated sequence of automated and personal touches between marketing and sales. Use for ABM, account-based marketing, target accounts, a new-logo account plan, multi-threading or an outbound play.
---

# ABM play

An ABM play tells one buying group the same story from several directions, with the right entry point for each role, and combines automated touches with personal conversations.

Read `knowledge-core/governance.md` first.

## Triggers

- Quarterly new-business planning, tier 1 accounts
- A signal at a target account (job ad, leadership change, funding, regulation, switching from a competitor)
- A deal stalls because only one contact is involved

## Inputs

- `01-icp-personas.md` (ICP, anti-ICP, buying group, triggers)
- CRM: accounts, contacts, history; signals from tools (e.g. intent data) with source and date
- The core story, `sales-narrative`, `story-bank`, `04-proof-library.md`
- `07-market.md`, section "Regional buying specifics", for outreach rules, language and the right entry point per region

## Steps

1. **Choose the accounts.** ICP fit (1–5) × signal strength (1–5) × access (1–5). Tiers: 1:1 (up to 10), 1:few (up to 50), 1:many.
2. **Evidence the signal.** Per account: which signal, source, date, hypothesis, what it means. No signal, no tier 1.
3. **Map the buying group.** Roles from 01: decision maker, champion, user, IT, procurement, influencer. Known contacts, gaps, ways in.
4. **A story per role.** Same core, different entry: which default hurts this role? Which number counts? Which story from the story bank fits?
5. **Build the sequence.** 4–6 weeks, roles in parallel. Per step: channel, sender (marketing, AE, SDR, executive, partner), automated or personal, content, goal. Personal contact where trust is built; automation where it scales relevance.
6. **Define the handoffs.** Which signal triggers which next step, who owns it, within what time window.
7. **Measure.** Buying group coverage, replies per role, meetings, pipeline, time to first meeting.

## Quality rules

- Personalize only with real, public, evidenced observations. Invent nothing.
- Respect privacy and marketing law (e.g. GDPR and local unfair-competition rules): clarify the legal basis for outreach and data use, honor opt-outs, no private data.
- Don't disparage competitors in outreach.
- Every message must be useful even if nobody replies.

## Output

`outputs/abm-play/YYYY-MM-DD-<tier-or-account>.md`: account list with scoring and signals, buying group map, story matrix, sequence, handoffs, measurement plan.

## Works with

- **Builds on:** `icp-builder` (fit and signals), 07, `strategic-narrative`, `story-bank` and `sales-narrative`; also `market-moment-campaign`.
- **Hands off to:** `content-writer` (messages), `messaging-check`, `deal-coach` once meetings happen.

## Approval

**Level 2 for the play design; individual messages inside an approved play are level 0.** Run the Compass first (quick check with `messaging-check`). Head of sales, head of marketing, PMM lead; data protection for new data sources.

---
Inspired by the skills `account-plan`, `stakeholder-map` and `account-tiering` (anthropics/knowledge-work-plugins, Apache-2.0) and `prospecting` (coreyhaines31/marketingskills, MIT), and by the publicly described combination of automated and personal touchpoints for which Robin Karakash received a GTM10 Award in 2025. Our own wording. Not affiliated with the people named.
