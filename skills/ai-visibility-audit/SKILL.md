---
name: ai-visibility-audit
description: Checks how AI answer engines (ChatGPT, Claude, Gemini, Perplexity, Copilot and others) describe the company, whether they put it on shortlists for real buyer questions, which sources they cite, and where that differs from the approved positioning - with a repeatable question set, dated results and actions for content, proof, reviews and analysts. Use for AI visibility, GEO, generative engine optimization, "how does ChatGPT describe us", AI search, AI shortlists, or LLM brand perception.
---

# AI visibility audit

**Learn · Feeding results back**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

More buyers ask an AI assistant before they ask a vendor. If the assistant describes us wrongly or leaves us off the shortlist, the first conversation starts behind. This audit makes that visible and repeatable.

Read `knowledge-core/governance.md` first.

## Triggers

- Quarterly, with the knowledge-core refresh
- After a repositioning, a launch or an analyst report
- Win/loss shows buyers who "asked ChatGPT" or never heard of us

## Not for

- Search engine rankings and technical SEO → outside this system
- Consistency of our own surfaces → `messaging-check` (consistency mode)

## Inputs

- `02-positioning-messaging.md` (one-liner, category, pillars, glossary), `08-customer-language.md`, `01-icp-personas.md` (buyer questions per stage), `03-competitors/`
- Access to the answer engines to test, or results the user pastes

## Steps

1. **Build the question set once, then reuse it.** 15–30 questions buyers really ask, per persona and buying step, in their words and languages (for DACH also German): problem questions ("how do I …"), category questions ("best tools for …"), comparison questions ("X vs. Y"), and direct questions ("what is [company]?"). Keep the set fixed between runs so results are comparable; add new questions as a separate block.
2. **Run each question** in each engine, in a fresh session without history, and record engine, model or version where shown, date, language and the full answer. Results vary between runs: run each question at least twice and note differences.
3. **Score each answer:**
   - mentioned? on the shortlist? in which position?
   - description correct, outdated or wrong, compared with the approved one-liner and category
   - which competitors appear, and how they are described
   - which sources the engine cites (own site, review sites, analyst pages, articles, forums)
4. **Find the patterns:** questions where we're missing, wrong facts that repeat, sources that shape the answers, where competitors win.
5. **Recommend actions** by cause: missing or unclear own content (→ `content-writer`), missing third-party proof (reviews, analyst coverage, case studies → `proof-harvest`, `analyst-briefing`), outdated facts on our pages or partner pages, category language that differs from how buyers ask (→ `positioning-workshop`, `customer-language-bank`). No tricks to manipulate engines.
6. **Compare with the last run** and record the trend.

## Quality rules

- Results are a dated sample from tools that change, not a measurement of the market. Label them as such.
- Record answers verbatim; never fill gaps from memory.
- Anonymize nothing about us, but never enter customer data or confidential information into the engines.

## Done when

- [ ] Fixed question set per persona, step and language
- [ ] Every question run at least twice per engine, with date and version
- [ ] Every answer scored: mentioned, shortlisted, description, competitors, sources
- [ ] Patterns and actions by cause, with owners; trend against the last run

## Output

`outputs/ai-visibility-audit/YYYY-MM-DD-ai-visibility.md`

```
## Summary: where we appear, where we're missing, what's wrong
## Question set (version)
## Results
| Question | Engine · version · date | Mentioned | Shortlist position | Description (correct / outdated / wrong) | Competitors | Sources cited |
## Patterns
## Actions
| Cause | Action | Skill | Owner | Date |
## Trend since last run
```

## Works with

- **Builds on:** `positioning-workshop`, `customer-language-bank`, `icp-builder`, `competitor-profile`.
- **Hands off to:** `content-writer`, `proof-harvest`, `analyst-briefing`, `positioning-workshop`, `pmm-impact-review`, `knowledge-core-refresh`.

## Approval

**Level 2:** PMM lead. Run the Compass first (quick check with `messaging-check`).

---
Inspired by the resonance and AI-answer checks in `narrative-resonance-monitor` (aaron-he-zhu/aaron-marketing-skills, Apache-2.0) and the publicly discussed practice of generative engine optimization. Our own structure and wording.
