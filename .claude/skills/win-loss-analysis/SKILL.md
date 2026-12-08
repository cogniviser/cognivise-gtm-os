---
name: win-loss-analysis
description: Monthly win/loss analysis from CRM deals and call transcripts, with every reason backed by a quote. Use for "why do we lose deals", win/loss, loss reasons, or win rate against competitors.
---

# Win/loss analysis

**Learn · Feeding results back**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Read `knowledge-core/governance.md` first.

## Triggers

Monthly before the win/loss review, or after a strategic deal closes (won or lost).

## Three lanes, on a rhythm

1. **Every decided deal, within a week:** mine the CRM and the calls. Find when the deal actually died: the call where the energy changed, not the date in the CRM.
2. **Buyer interviews, 2–6 weeks after the decision:** all strategic deals plus a rotating sample of the rest, both wins and losses. Never run by the account's own rep; buyers tell an outsider what they don't tell the rep.
3. **The market view, quarterly:** reviews and public comments about us and the main competitors, as a hypothesis check.

Keep learning separate from rating reps. If reps fear the analysis, the data gets worse.

## Not for

- Monthly customer feedback from the existing base → `voice-of-customer`
- One open deal → `deal-coach`
- Churn of existing customers → `adoption-expansion`

## Inputs

- CRM: closed deals in the period (stage, amount, segment, competitor field, loss reason, notes)
- Call transcripts for these deals (discovery, demo, negotiation)
- Interviews with buyers after the decision, where possible (20–30 minutes, ideally run by someone outside sales; guide: `icp-builder/references/buyer-interview.md`). Buyers tell an outsider what they don't tell the rep.
- `knowledge-core/01-icp-personas.md`, `02-positioning-messaging.md`, `03-competitors/`

## Steps

1. Segment the deals: won / lost / no decision; by competitor and segment. Treat "no decision" as its own outcome: the opponent there is the status quo, not a competitor.
2. Derive the real reasons for each deal from the transcripts. The CRM loss-reason field is often incomplete: treat it as a hypothesis until a buyer or a transcript confirms it. **Put the rep's stated reason next to what the record shows.** The gap is a coaching signal, not a verdict. Ask what the buyer did next after each loss.
3. Back every reason with **at least one verbatim quote** (deal ID, call date). Label each reason as stated (what the buyer or the rep said) or revealed (what the buyer did: chose a competitor, stayed with the status quo, cut the scope, asked for a discount). Weight revealed reasons higher.
4. Group reasons into patterns: product gap, price and value, messaging and understanding, sales process, trust and references, timing. Mark each as **controllable** (we could have changed it) or **structural** (budget cut, acquisition). Rank by number of deals **and** by deal value. Keep the source visible: a reason the buyer named and a reason the rep selected are never added up as one number.
   - **A reason that appears on both sides is not predictive.** If "price" shows up in wins and losses alike, it doesn't explain the outcome.
   - **Where losses die:** the share of losses per stage and the median days in it. Compare deal size and cycle length for wins and losses.
   - **What wins have in common,** as "n of N" (e.g. "9 of 12 wins had three or more contacts by stage 2").
   - **No decision gets its own look:** good-fit accounts that stayed with the status quo. What anxiety or habit stopped them?
5. **Objection catalogue.** List the objections by how often they occur, with verbatim quotes. For each, name where it should have been answered earlier (website, first call, qualification, proposal) so it stops arriving late.
6. Compare the patterns with the messaging architecture: where does a pillar not land? Where does a competitor argue better?
7. One recommendation per pattern, with an owner, split into systemic (process, messaging, product), coaching, and data to start capturing.
8. **Replication play (optional).** From the wins: the pattern that repeats (segment, trigger, buying group, first contact, assets used, time to proposal), as n of N. Turn it into a lookalike list and a play for `abm-play`, and a note for `icp-builder` if the pattern changes the ICP. Name what the pattern can't explain.
9. **Close the loop:** check last month's recommendations. Did the change move win rate, cycle length or the no-decision rate?
10. Check the data: where the CRM loss reasons disagree with what buyers said, propose a sharper loss-reason list to RevOps.

## Quality rules

- No reason without a quote. Quotes short and verbatim.
- Pseudonymize customer-side people ("CFO, machinery, 800 employees").
- State the sample size; with fewer than ten deals, label results as a tendency. Below five, don't analyse patterns; list the deals. No percentages for small qualitative samples: write "4 of 7".

## Done when

- [ ] Every reason has a quote and a label: buyer-stated, rep-selected or revealed
- [ ] Patterns marked controllable or structural, ranked by count and value
- [ ] Reasons appearing on both sides flagged as not predictive
- [ ] Where losses die, by stage; what wins have in common, as n of N
- [ ] Objection catalogue with frequency and where to pre-empt
- [ ] Last month's recommendations checked

## Output

`outputs/win-loss-analysis/YYYY-MM-win-loss.md`

```
## At a glance
period · deals won / lost / no decision · win rate overall and per main competitor

## The three most important patterns
1. [pattern] · controllable / structural · x deals, € value · evidence: "…" (deal ID, date) · buyer-stated / rep-selected / revealed
   Recommendation: … · owner: …

## Where losses die
| Stage | Share of losses | Median days |

## What wins have in common (n of N)

## No decision: what stopped good-fit buyers

## Objection catalogue
| Objection | How often | Quote | Where to answer it earlier |

## Last month's recommendations: what moved

## Per competitor
| Competitor | Won | Lost | Main reason | Evidence |

## Proposed changes
- Knowledge core: …
- Battlecards: …
- Product: …
- CRM loss reasons (RevOps): …
```

## Works with

- **Builds on:** the CRM, call transcripts, buyer interviews and `deal-coach` notes; also `adoption-expansion`, `business-case-narrative`.
- **Hands off to:** `battlecard-update`, `voice-of-customer` (product brief), `proof-harvest`, `icp-builder` (anti-ICP), `pricing-packaging`, `positioning-workshop` (quarterly refresh), RevOps (loss reasons); also `competitor-profile`, `knowledge-core-refresh`, `market-landscape`, `rep-onboarding`, `story-bank`, `thought-leadership`, `customer-language-bank`, `gtm-strategy`, `objection-library`, `pmm-impact-review`.

## Approval

**Level 2:** PMM lead. Run the Compass first (quick check with `messaging-check`). Decisions are taken in the monthly win/loss review with sales and product.

---
Inspired by the skills `win-loss-program` and `objection-mining` (swan-gtm/gtm-skills, MIT: three lanes, rep-vs-record gap, pre-empt where objections arise), `win-loss-review` (anthropics/knowledge-work-plugins: where losses die), `win-loss-analysis` (LeadMagic/gtm-skills; mohitagw15856/pm-claude-skills, MIT; sidchaudhary/gtm-skills, MIT: controllable vs. structural, buyer-stated vs. rep-selected, reasons on both sides). Expressed in our own words; not affiliated.
