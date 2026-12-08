# Method: abm-play

## Where it comes from

| Source | License | What we use | Accessed |
|---|---|---|---|
| ITSMA and ABM Leadership Alliance benchmark studies; Demandbase "ABM Success Blueprint" workbook | public, ideas only | three tiers (1:1, 1:few, 1:many); 1:few clusters of about 5–15 accounts with the same issue; blending tiers | 2026-12-08 |
| Gartner on B2B buying groups (as reported by LeanData, 2025, and a Gartner press release of 2025-05-07) | public, ideas only | six to ten decision makers for a complex purchase; relevance to the whole group helps consensus, relevance to one person alone hurts it | 2026-12-08 |
| IHK guidance on § 7 UWG (IHK München, Stuttgart, Ulm and others) | public, ideas only | Germany: email advertising needs prior express consent, also B2B; B2B calls need at least presumed consent based on a concrete interest | 2026-12-08 |
| anthropics/knowledge-work-plugins `account-plan`, `stakeholder-map`, `account-tiering` | Apache-2.0 | account plan structure, buying group map | 2026-11 |
| LeadMagic/gtm-skills `abm-strategy`, `signal-scoring` | MIT | signal decay, ABM measured on accounts | 2026-11 |
| swan-gtm/gtm-skills `abm-measurement-framework`, `icp-fit-and-buying-readiness` | MIT | account-level metrics; fit apart from readiness; what not to infer | 2026-11 |
| coreyhaines31/marketingskills `prospecting` | MIT | research before outreach | 2026-11 |
| Robin Karakash (publicly described practice) | ideas only | automated and personal touches combined | 2026-11 |

This is not legal advice. The outreach table is a planning aid; data protection or a lawyer decides.

## The decisions

| Situation | Rule | Why |
|---|---|---|
| Anti-ICP account | exclude, name the rule | effort on accounts outside the ICP lowers win rate (Kelvra: 47 % in ICP, 23 % outside, `01`) |
| Existing customer or open deal | route to `adoption-expansion` or `deal-coach` | different job, different owner |
| Tier 1 | fit 4+ and signal 4+ | fit without a trigger is a nurture account; a trigger without fit is noise |
| More tier 1 candidates than capacity | rank by signal strength, then days to expiry; the rest go to tier 2 | an account nobody works is not a tier 1 account |
| Behavioural signal alone (download, page view, intent spike) | strength 2 at most, never tier 1 | it shows curiosity, not a reason to buy |
| Signal past expiry | strength 1 | a stale signal points at a decision already made |
| Personal or sensitive information found | leave it out and say so | it harms the person and breaks data protection; it never helps a B2B case |
| Stories per role differ in claims | not allowed; roles differ in entry and emphasis only | individual relevance without group relevance hurts consensus (Gartner) |
| Channel rule unclear for a region | `[OPEN]`, Level 3 | a wrong first touch costs the account and can cost a fine |
| No role engaged after 6 weeks | account to nurture | effort moves to accounts that respond |
| Fit 4+ with an expired or weak signal | tier 2 while the cluster has capacity, else nurture | the fit is real; only the timing is unknown |
| Tier 2 cluster smaller than 5 accounts | allowed; say that it is small | a cluster is defined by the shared problem, not by size |
| A published figure (annual report, press release) | expiry counts from the publication date; check that the figure is the latest period published | an older report can be republished with a new date |

## Fit scale (1–5)

| Score | Meaning |
|---|---|
| 5 | all ICP must-haves in `01` met |
| 4 | all but one; size and technician count both met |
| 3 | two met |
| 2 | one met |
| 1 | none met, but not anti-ICP |
| excluded | an anti-ICP rule applies |

## Signal strength (1–5) and expiry

| Strength | Signal | Expiry |
|---|---|---|
| 5 | an ICP trigger from `01`, public or first-party source, dated (new head of service in place; new response-time contracts; turnover above 15 %) | news, announcements: 90 days; published company figures: 180 days |
| 4 | an ICP trigger in progress (job ad for the head of service role) | job ads: 60 days |
| 3 | a related, dated signal (hiring technicians, an ERP project) | 60 days |
| 2 | behavioural only (download, page view, intent spike) | 30 days |
| 1 | expired or undated | – |

The thresholds are our rule, not a benchmark. Review them after two quarters against the accounts that turned into pipeline.

## Outreach channels by region (first touch, new contacts)

| Channel | Germany (§ 7 UWG, per IHK guidance) | Austria | Switzerland |
|---|---|---|---|
| Email | only with prior express consent, also B2B | `[OPEN: check before use]` | `[OPEN: check before use]` |
| Phone | B2B only with presumed consent: a concrete, specific interest of that company | `[OPEN]` | `[OPEN]` |
| Letter, direct mail | allowed; honour an objection | `[OPEN]` | `[OPEN]` |
| Event invitation in person, partner introduction, referral | allowed | allowed | allowed |
| Ads to an account list | allowed if the data source is lawful (data protection) | same | same |
| LinkedIn message | platform rules; treat like personal outreach, no automated mass messages | same | same |

Once a contact has replied or agreed, follow-up uses the channel they chose.

## Lenses for the role entry

| Role (from `01`) | Entry | Number that counts |
|---|---|---|
| Head of service (champion) | response times with too few technicians | first-time fix, planning hours |
| CFO / commercial director | service margin | cost of return visits |
| IT / ERP owner | master data stays in the ERP | integration effort |
| Dispatcher (user) | fewer calls and plan changes | calls per day |
| Procurement | terms, references, exit | total cost |

## When the method doesn't fit

- Fewer than about 20 accounts in the ICP: sell one deal at a time with `deal-coach`.
- A purchase with one decision maker: a sequence for one person, no buying group map.
- Existing customers: `adoption-expansion`.
