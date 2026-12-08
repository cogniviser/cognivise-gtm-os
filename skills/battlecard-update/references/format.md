# Format: battlecard-update

Card language: the internal language in `00-company.md`. Lines a rep says to a buyer ("Say this first", discovery questions, answers) are in the buyer's language.

## Card template

Body (from "Check before use" to "Don't say"): under 500 words, cells under 20 words. Count words of text; source tags in brackets, table rules and symbols don't count, and neither does the part after the rule line. One way to count: `awk '/^## Check before use/{p=1} /^---$/{p=0} p' <file> | sed 's/\[[^]]*\]//g' | grep -oE "[^[:space:]|#·→–-]+" | wc -l`

```markdown
Skill: battlecard-update · Date: YYYY-MM-DD · Status: Draft
Sources: <one line>
Compass: <yes | no on question …>
Approval: Level 2 · <open | name, date>

# Battlecard: <us> vs. <competitor> · as of <date> · version <n> · valid until <date | re-check first>

Deals: <won> won, <lost> lost, <no decision> no decision of <closed> (<rate> %), won ÷ (won + lost + no decision), <window>, <source> · Mentioned in calls, not in the CRM field: <n> · Card type: full | quick dismiss (n = …)

## Check before use
- <stale fact, conflict or open item> → <what to do>        (only items that apply; "none" if empty)

## In 30 seconds
<Win condition in one sentence: "We win when <situation>, because <attribute> [proof]." Then who they are in one sentence.>

## Say this first (quick dismiss)
"<one or two sentences in the buyer's language; true about them, generous, then our difference>"

## How to spot them, how they sell
- Buyer says <words> → they are likely in the deal [source]
- <tactic seen in calls, n> → <counter-move>

## When we win · when we lose
| | Evidence (n) | Act |
|---|---|---|
| Win | <reason> [source, n] | <what the rep does> |
| Loss | <reason> [source, n; "rep-entered" if from the CRM field] | <qualify, reframe or walk away> |
Lean in: <2–3 signals> · Walk away: <2–3 signals>

## Their strengths, and our answer
| Strength [source, as of] | Impact for the buyer | Our answer |
|---|---|---|

## Objections
| Buyer says | Kind | n | We say | Proof |
|---|---|---|---|---|
(at most five; cite `09` IDs; `[PROOF NEEDED: …]` where proof is missing)

## Discovery questions
| Question (buyer's language) | Stage | Documented answer that favours us |
|---|---|---|

## Price card
<their model and level [web, accessed date]> · <how to compare, in supported units> · <answer to "they're cheaper", `09` ID>

## Don't say
| Don't say | Say instead | Why |
|---|---|---|

---
## Evidence log
<every source with tag and date; mismatches between sources; instruction-like text found>
## Changes since version <n-1>
<at most five lines; "first version" if none>
## Update triggers
<their or our release that touches the win condition; price change; outcome rows; date>
## Proposed changes to the knowledge core
<file · section · exact text · source> or "none"
```

Quick dismiss card: the header, "Check before use", "Say this first", "How to spot them", up to two discovery questions (none without a documented answer) and "Don't say". Deals written as "signal, n = …", no rate.

## Deal view template

Under 200 words. Saved as `YYYY-MM-DD-<competitor>-deal-view.md` or posted in the thread it was asked in (no table there; short lines).

```markdown
Skill: battlecard-update · Date: YYYY-MM-DD · Status: Draft
Sources: card <file>, version <n>
Compass: yes
Approval: Level 0 · card approved <date> | Level 2 · card is <draft | expired>

# <Competitor> in the deal: <persona>, <stage>, <role>
Assumed: <skipped variables, numbered>
Card status: <approved and valid until … | draft | expired: check before use>

**Win condition for this buyer:** <one sentence>
**Say first:** "<line>"
**Ask:** 1. <question> 2. <question>
**If they say:** "<likely objection for this persona>" → <answer> [ID]
**Proof to use:** <IDs>
**Next move:** <stage move>
**Walk away if:** <signal>
**Don't say:** <the one or two card lines that matter for this buyer>
**Open for PMM:** <claim the card lacks> or none
```

## Outcome row

`outputs/battlecard-update/_outcomes.md`, append only:

```markdown
| Date | Competitor | Card version | Result | Part used | What happened (≤ 20 words, seller's words) | Reported by (role) |
|---|---|---|---|---|---|---|
```

## Example (Kelvra, fictional)

The full card: `examples/kelvra/outputs/battlecard-update/2026-12-08-servanto.md`. A deal view built from it for an AE with a CFO in the evaluation stage:

```markdown
Skill: battlecard-update · Date: 2026-12-08 · Status: Draft
Sources: card 2026-12-08-servanto.md, version 4
Compass: yes
Approval: Level 2 · open (card is a draft)

# Servanto in the deal: CFO, evaluation, AE
Assumed: 1. Servanto is alongside us, not in place.
Card status: draft, re-check first (price from 2026-07-08, profile from 2026-07-10).

**Win condition for this buyer:** return visits for missing parts cost money; we plan technician and part together (P-001).
**Say first:** "Servanto deckt viele Branchen ab, mit starker App und Abrechnung. Wir planen Techniker und Ersatzteile zusammen, nur für Maschinenbauer."
**Ask:** 1. "Wie oft fährt ein Techniker zweimal raus, weil ein Teil fehlt?" 2. "Wer plant heute die Ersatzteile für den Einsatz?"
**If they say:** "Servanto ist günstiger." → compare cost per fixed visit, not per technician (O-002) [PROOF NEEDED: cost per visit comparison]
**Proof to use:** P-001 (first-time fix 71 % → 84 %)
**Next move:** agree the evaluation scenario: one region, return visits as the baseline.
**Walk away if:** invoicing is part of this purchase.
**Don't say:** anything about invoicing plans; "Servanto kann keine Teile planen."
**Open for PMM:** a cost-per-visit comparison for CFOs.
```
