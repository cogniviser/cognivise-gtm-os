---
name: persona-message-test
description: Tests messages, headlines or campaign copy against the personas of the buying group and simulates their reaction as a pre-test. Use for message testing, pre-selecting headlines for an A/B test, or "how does this land with the CFO, IT or the champion".
---

# Persona message test

Read `knowledge-core/governance.md` first.

## Triggers

Before campaigns, launches or website changes, when several variants are on the table.

## Inputs

- 2–5 variants of the message
- `01-icp-personas.md` (goals, concerns, objections per role)
- `voice-of-customer` outputs (real customer language)

## Steps

1. For each relevant persona, read the variant from their point of view: Do I understand within five seconds what this is? Is it relevant to me? Do I believe it? What's missing?
2. Score clarity, relevance and credibility (1–5) per variant and persona, with a short reason.
3. Name the strongest variant per persona and overall; propose an improved variant.

## Quality rules

- **A simulation doesn't replace a real test.** Always label the result as a pre-selection and recommend a real test (customer interviews, A/B test, message-testing panel).
- **Judge the real test by what it produces downstream,** not by clicks: score the first 15–20 conversations each variant generates for fit (ICP), urgency and budget (0–3 each), and keep the variant whose conversations score highest.
- Tie every score to concrete persona traits, not taste.

## Output

`outputs/persona-message-test/YYYY-MM-DD-<topic>.md`

```
| Variant | Persona | Clarity | Relevance | Credibility | Reason |
## Recommendation
## Improved variant
## Proposal for the real test
```

## Works with

- **Builds on:** variants from `content-writer`, `market-moment-campaign` or `positioning-workshop`; personas from `icp-builder`; also `messaging-check`.
- **Hands off to:** the real test (interviews or A/B), then `content-writer` for the winning variant.

## Approval

**Level 0.** Run the Compass first (quick check with `messaging-check`). PMM decides which variants go into the real test.
