# Method: battlecard-update

## Where it comes from

| Source | License | What we use | Accessed |
|---|---|---|---|
| Klue, Competitive Battlecards 101 series and blog (klue.com/blog/battlecards) | public blog, ideas only | quick dismiss for early calls, landmines for later stages, "know, say, show" layers, start with one strong card per competitor | 2026-12-08 |
| Crayon, blog on measuring battlecards (crayon.co/blog/optimizing-battlecards) and State of CI reports | public, ideas only | competitive win rate counted on head-to-head deals only; set a baseline before the rollout | 2026-12-08 |
| Gong, sales battle card example (gong.io/blog/sales-battle-card-example) | public, ideas only | avoid the feature comparison trap; frame around the buyer's job | 2026-12-08 |
| stefanoskarakasis/Product-Marketing-Skills, `competitive-battlecard` | MIT | deal lenses, a one-sentence win condition, walk-away signals, conceding what they own, an outcome log shown only from two reports | 2026-12-08 |
| LeadMagic/gtm-skills, `battlecard-builder` | MIT | fact → impact → act | 2026-11 |
| sidchaudhary/gtm-skills, `objection-handling` | MIT | missing proof stays visible as a marker | 2026-11 |
| anthropics/knowledge-work-plugins, `handle-objection` | Apache-2.0 | objection versus negotiation | 2026-11 |

All wording here is ours. B2B software in DACH adds two things: buyers check claims with their own works council, IT and procurement, so an unsourced line costs more trust; and comparative advertising is regulated, so anything that could leave the company needs Level 3.

## The decisions

| Situation | Rule | Why |
|---|---|---|
| Competitor in 5 or more closed deals in four quarters | full card | below five, patterns are noise; governance counts five as the line between signal and pattern |
| 1 to 4 deals | quick dismiss card, "signal, n = …" | reps still need a sentence when the name comes up; a full card would invent patterns |
| 0 deals | no card | nothing to learn from; a market move goes to `competitor-profile` |
| Two sources give different deal counts | show both with scope; lead with the one that covers more of the window (larger n, later date); explain the gap under "Check before use" | a silent choice hides a data problem from the PMM; two runs on the same data must lead with the same number |
| CRM loss reason entered by a rep | hypothesis until a call or the buyer confirms it | reps pick the easiest field value ("price", "timing") |
| Call mentions a competitor the CRM field misses | report the mismatch, count the deal as "competitor mentioned" separately | competitor fields are often left at status quo |
| Matching a call to a CRM deal | match when the call names the deal ID; or when employees and technicians are equal and the close date is within 14 days of the call; tag `[inferred: match]`. Otherwise report the call as unmatched | a guessed match moves evidence to the wrong deal |
| Competitor fact older than 90 days, price older than 30 | "Check before use", not deleted | the rep needs to know it exists and that it may be wrong |
| No public evidence of a capability | "no public evidence of X, as of date" | absence on a website is not proof of absence in the product |
| They document something we usually claim | drop it from our side | a rep who claims parity-as-advantage loses the room |
| Objection answer exists in `09` | cite the ID, add only the competitor twist | one home per answer; two versions drift apart |
| Objection or indecision | never answer with a discount | a discount confirms the doubt and trains buyers to ask again |
| Discovery question without a documented answer | leave it out | an undocumented trap hands the competitor a stage |
| Roadmap topic would answer a loss | follow `05`: "not to be named" stays unnamed, "NDA only" stays in the deal | a promise on a card spreads to every rep |
| Outcome reports | shown from 2 rows in 180 days, as "seller-reported" | one story is an anecdote; outcomes are not a win rate |
| Our cost compared with theirs | only in units an approved source supports | a per-technician comparison against a suite invites the wrong frame |
| A user calls a competitor fact current | record it as `[stated: role, date]`; keep the fact under "Check before use" until a dated source confirms it | a statement without a date or page can't be checked by the next reader |
| Won deals carry no reasons | take the attribute from `02`, tag the situation `[inferred]`, add a gap | the win condition must not borrow from deals against other competitors as if they were evidence |

## Competitive win rate

Won ÷ (won + lost + no decision), closed deals in the last four quarters where the competitor was in the deal. Write it with n: "8 of 18 (44 %), CRM FY2026". Open deals never count. When the competitor field is unreliable, give a second count for "competitor mentioned in calls" and say which one the card uses.

## Order of work

1. Count first. The count decides between a card and a quick dismiss, so nothing else is worth writing before it.
2. Evidence second, dated. Facts decide what the card may say.
3. Losses before wins. Honest losses make the win condition credible.
4. Their strengths before our answers. The answer must fit a strength that is really there.
5. "In 30 seconds" and "Say this first" last. They summarise what the evidence shaped.

## Lenses for the deal view

Layout never changes; emphasis does.

**Persona: lead with**

| Persona | Lead with | Avoid |
|---|---|---|
| General buyer (persona unknown) | the win condition and one discovery question | price and feature detail |
| Economic buyer (CFO, managing director) | the cost of the status quo and the business metric with proof | feature lists |
| Champion (head of service) | a sentence they can repeat internally | claims they can't defend |
| Technical evaluator (IT) | integration, data, security, proof IDs | price |
| Procurement | terms, total cost, exit, references | product pitch |
| End user (dispatcher, technician) | the daily workflow | cost |

**Stage: next move**

| Stage | Move |
|---|---|
| Prospecting | one question that earns a meeting |
| Discovery | questions that bring out the need where we are strong; set evaluation criteria early |
| Evaluation | shape the test: criteria, baseline, one scenario from the win condition |
| Negotiation | total cost, risk, a reason to decide now; no new claims |
| Renewal | value delivered since signing |

**Their status: posture**

| Status | Posture |
|---|---|
| Incumbent | displace: make staying cost more than switching |
| Alongside us | win the criteria |
| Final two | the evaluation scenario and walk-away signals |
| Status quo | name the cost buyers named themselves (`03-competitors/status-quo.md`); never a new figure |

**Role: emphasis**

| Role | Emphasis |
|---|---|
| AE | win condition, objections, next move |
| SDR | quick dismiss and one question |
| Solutions engineer | discovery questions and the test scenario |
| CSM | proof of value, early signs of a rival pitch |
| Partner | where we complement them; what they must not say |

## When the method doesn't fit

- The buyer compares a whole category, not a vendor (for example "suite or specialist"): use `positioning-workshop` or `sales-narrative`.
- The competitor is a partner in other deals: Level 3 and the partner owner decide what the card may say.
- The request is for a public comparison page: Level 3, legal review; this skill writes internal cards only.
