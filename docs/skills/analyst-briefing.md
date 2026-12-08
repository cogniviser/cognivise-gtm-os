# Analyst briefing: one session with an analyst, prepared and followed up

You get a few sessions a year with the analysts your buyers read. This skill makes each one count. Before the session, it builds a kit your CEO and product owner can present from: one message, a storyline timed to the slot, demo moments tied to the analyst's own criteria, honest answers to the hard questions, and a list of what nobody says. After the session, it turns your notes into decisions with owners and dates.

## Use it when

- a briefing or inquiry is booked, or `analyst-radar` says one is due
- a report's briefing window opens, or you ship a major release
- you have notes from a session and want to know what to do with them

Don't use it for the analyst calendar and which sessions to hold (`analyst-radar`), for a Magic Quadrant, Wave or MarketScape questionnaire (`analyst-evaluation`), or for writing the slides (`content-writer`).

## Before you start

1. Best with `02` (your one-liner and pillars), `04` (approved proof and which customers agreed to talk to analysts), `05` (what may be said about the roadmap) and `06` (which analyst covers what). Without `06` it asks five quick questions.
2. Know the slot length and whether you have a contract with the firm. Without a contract you can brief, but you can't ask for the analyst's opinion.
3. Type: "Prepare our January briefing with <firm>, 30 minutes" or "Here are my notes from Friday's briefing."

## What you get back

A kit under 1,000 words plus tables, or a feedback review under 600, saved to `outputs/analyst-briefing/`. From the Kelvra example:

> | Criterion | Our evidence | In the kit |
> |---|---|---|
> | 4 ERP integration | connector for two ERP families; the ISO 27001 certificate doesn't prove ERP fit | demo shows the connector; no fit claim |
> | 5 Installed-base and machine data | in our positioning, not in the product file, no proof | gap: left out until product confirms |

## How it stays accurate

- It treats a briefing as on the record: no internal or expired proof, no roadmap item that is under NDA or not to be named.
- Every analyst term and criterion has a source and the date it was read.
- Reference customers appear only with consent for analyst contact.
- Revenue, retention and win rates go to leadership as a decision before the session.
- It never asks for, promises or implies a placement, and never links a purchase to coverage.
- Leadership and the PMM lead approve the kit and everything sent to the analyst (Level 3).

## How it learns

The review proposes updates to `06` (session log, criteria, thresholds the analyst stated). A positioning change goes to `positioning-workshop` with its evidence. Product gaps go to `voice-of-customer`, and missing references to `proof-harvest`. One analyst's remark stays a signal until a second source matches it.

## Status

Tested: 3 of 6 cases pass, 3 partial on 2026-12-08 (one Haiku runner, tier B). The three fixes are listed in `evals/results.md` and not yet made; the partial cases have not been re-run. Not yet proven with a real company. Check the first results against your own judgement.
