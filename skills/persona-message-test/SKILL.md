---
name: persona-message-test
description: Tests messages, headlines or campaign copy against the personas of the buying group and simulates their reaction as a pre-test. Use for message testing, pre-selecting headlines for an A/B test, or "how does this land with the CFO, IT or the champion".
---

# Persona message test

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Read `knowledge-core/governance.md` first.

## Triggers

Before campaigns, launches or website changes, when several variants are on the table.

## Not for

- Checking one asset against the rules → `messaging-check`
- Proving which message wins in the market → a real test with buyers (this skill only pre-selects)
- Inventing personas → `icp-builder`; personas here come from 01 only

## Inputs

- 2–5 variants of the message
- `01-icp-personas.md` (goals, concerns, objections per role)
- `voice-of-customer` outputs (real customer language)

## Steps

1. **Ground each persona before playing it.** Take goals, fears, objections and words from `01-icp-personas.md` and from real quotes (calls, reviews). Rate the grounding high (several sources), medium (one source) or low (inferred). Drop a persona you can't ground: a confident invented persona does more damage than one fewer reader.
2. **Build the panel:** 3–5 relevant personas from the buying group, always one **sceptical buyer** who has seen many vendors, and for budget topics the **finance view** (payback, risk, hidden cost).
3. **Read each variant as that persona:** Do I understand within five seconds what this is? Is it relevant to me? Do I believe it? What's missing? What would I ask next?
4. **Every persona finds at least one weakness per variant.** "Looks fine" counts only if the persona names three specific criteria the variant meets. You wrote or know the draft, so you share its blind spots; this rule forces a real change of view.
5. Score clarity, relevance and credibility (1–5) per variant and persona, with a reason tied to a persona trait. A weakness named by two or more personas moves up one severity level.
6. **Verdict per variant:** go / go with changes / stop. Name the strongest variant per persona and overall; propose an improved variant.
7. **Design the real test.** Hypothesis: "Because [evidence], we believe [variant] will lead [persona] to [behaviour], measured by [metric]." One variable at a time. Check volume first: most B2B pages don't get enough traffic for a valid A/B test, so plan interviews or a sales-conversation test instead.

## Quality rules

- **A simulation doesn't replace a real test.** Always label the result as a pre-selection and recommend a real test (customer interviews, A/B test, message-testing panel).
- **Judge the real test by what it produces downstream,** not by clicks: score the first 15–20 conversations each variant generates for fit (ICP), urgency and budget (0–3 each), and keep the variant whose conversations score highest.
- Tie every score to concrete persona traits, not taste.
- The persona is a lens that directs attention. A finding must stand on its own; "the CFO wouldn't like it" needs a reason the CFO actually holds.

## Done when

- [ ] Every persona has a grounding rating and its sources; ungroundable personas dropped
- [ ] A sceptical buyer is in the panel
- [ ] Every persona named at least one weakness per variant, or three criteria met
- [ ] Verdict go / go with changes / stop per variant
- [ ] A real test with hypothesis, metric and a volume check

## Output

`outputs/persona-message-test/YYYY-MM-DD-<topic>.md`

```
## Panel
| Persona | Grounding (high / medium / low) | Sources |
## Scores
| Variant | Persona | Clarity | Relevance | Credibility | Weakness found | Reason |
## Verdict per variant (go / go with changes / stop)
## Recommendation
## Improved variant
## Proposal for the real test
```

## Works with

- **Builds on:** variants from `content-writer`, `market-moment-campaign` or `positioning-workshop`; personas from `icp-builder`; also `messaging-check`.
- **Hands off to:** the real test (interviews or A/B), then `content-writer` for the winning variant; also `positioning-workshop`.

## Approval

**Level 0.** Run the Compass first (quick check with `messaging-check`). PMM decides which variants go into the real test.

---
Inspired by the skills `named-persona-adversarial-review` and `adversarial-reviewer` (alirezarezvani/claude-skills, MIT: grounding before role-play, every reviewer finds something, agreement raises severity), `ab-testing` (coreyhaines31/marketingskills, MIT: hypothesis and volume) and `message-validation` (swan-gtm/gtm-skills, MIT: judge by the conversations a message produces). Expressed in our own words; not affiliated.
