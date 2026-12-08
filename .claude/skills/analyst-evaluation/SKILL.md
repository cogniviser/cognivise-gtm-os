---
name: analyst-evaluation
description: Prepares a formal analyst evaluation such as a Gartner Magic Quadrant or Critical Capabilities, a Forrester Wave or an IDC MarketScape - checks inclusion criteria, maps the published evaluation criteria to our evidence, finds the gaps, plans references, the questionnaire and the demo, and works back from the report date. Use for Magic Quadrant preparation, Forrester Wave, MarketScape, an analyst questionnaire or RFI, inclusion criteria, or "are we ready for the evaluation".
---

# Analyst evaluation

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

A formal evaluation is decided months before the report: by inclusion criteria, the evidence in the questionnaire, the references and the demo. This skill makes the gaps visible early, while they can still be closed.

Read `knowledge-core/governance.md` first.

## Triggers

- `analyst-radar` shows a relevant evaluation within 12 months
- An invitation, questionnaire or RFI arrives
- After a placement: the review of what to change next time

## Not for

- A single briefing → `analyst-briefing`
- Promoting a placement → `market-moment-campaign`, within the firm's citation rules

## Inputs

- `06-analyst-landscape.md`, the public description of the evaluation (inclusion criteria, evaluation criteria, timeline) with date accessed
- `05-product-roadmap.md`, `04-proof-library.md` (references with consent for analyst calls), `02-positioning-messaging.md`, `03-competitors/` (their likely placements and strengths)
- Earlier questionnaires, feedback and placements

## Steps

1. **Check inclusion.** For each published inclusion criterion (revenue, customers, regions, capabilities): met / not met / unclear, with evidence. If not met, say so early and plan for the next cycle or a different report.
2. **Map the evaluation criteria.** Per criterion: our evidence (capability, proof ID, customer number, documentation), its strength (strong / partial / missing) and the competitor we'll likely be compared with.
3. **Find the gaps and decide.** For each partial or missing item: can it be closed before the deadline (documentation, a reference, a demo scene), or must it be answered honestly as a limit? Never stretch a capability that isn't released.
4. **Plan references.** Which customers fit the analyst's reference profile (segment, region, use case), have consented to analyst calls, and haven't been asked too often? Brief them on what to expect; never script their answers.
5. **Questionnaire.** Answer from the knowledge core; every claim with evidence; consistent with what was said in earlier briefings. One owner per section, one final editor.
6. **Demo script** mapped to the criteria, with the scenarios the firm asks for.
7. **Timeline back from the report date:** questionnaire, references, demo, fact check of the draft. Owners and dates.
8. **After the placement:** what moved, what didn't and why; changes to product, proof and positioning for next time.

## Quality rules

- Never promise or imply influence. No incentives to analysts or references.
- Public criteria only with source and date accessed; firm documents follow the firm's confidentiality rules.
- Consistency with earlier statements beats a better-sounding answer.

## Done when

- [ ] Inclusion criteria rated with evidence
- [ ] Every evaluation criterion mapped to evidence and rated
- [ ] Each gap decided: close before deadline or answer honestly
- [ ] References with consent and briefing; questionnaire owners; demo script
- [ ] Timeline back from the report date with owners

## Output

`outputs/analyst-evaluation/YYYY-MM-DD-<report>.md`

```
## Inclusion
| Criterion | Met / not met / unclear | Evidence |
## Evaluation criteria
| Criterion | Our evidence | Strength | Likely comparison | Gap decision |
## References
## Questionnaire plan
## Demo script
## Timeline
## After the placement (filled in later)
```

## Works with

- **Builds on:** `analyst-radar`, `analyst-briefing`, `proof-harvest`, `product-intake`, `competitor-profile`.
- **Hands off to:** `proof-harvest` (missing references), `voice-of-customer` (product gaps), `pmm-impact-review`, `market-moment-campaign` (only after publication, within citation rules).

## Approval

**Level 3:** leadership and the PMM lead; questionnaire answers also by the product owner. Run the Compass first (quick check with `messaging-check`).

---
Our own structure, based on the publicly described evaluation processes of analyst firms. Not affiliated with any analyst firm.
