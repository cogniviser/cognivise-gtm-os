# Method: ai-visibility-audit

## Where it comes from

| Source | License | What we use | Accessed |
|---|---|---|---|
| Aggarwal et al., "GEO: Generative Engine Optimization", KDD 2024 (arXiv 2311.09735) | paper, ideas only | visibility in generative answers needs its own metrics; adding citations, quotations and statistics raised visibility by up to 40 % in their benchmark; effects differ by domain | 2026-12-08 |
| aaron-he-zhu/aaron-marketing-skills `narrative-resonance-monitor` | Apache-2.0 | checking AI answers against the intended narrative | 2026-11 |

## The decisions

| Situation | Rule | Why |
|---|---|---|
| Question set | 15–30 questions, four types (problem, category, comparison, direct), tagged with persona and language, versioned | fewer can't show patterns; more can't be run three times per engine |
| New questions | a separate, labelled block; the old set stays | otherwise no run can be compared with the last |
| Runs | at least 3 per question and engine, fresh session, no history | answers vary from run to run; one run is an anecdote |
| Engines | the ones the buyers use; at least two | one engine is one vendor's view |
| Mode | record web search on or off | the same engine answers differently with and without search |
| Wrong fact | checked against `05` limits, `04` proof status and `02` before it is called wrong | the knowledge core is the reference, not the auditor's memory |
| Harm order | capability we don't have or price never published > outdated proof or fact > wording | a false capability creates buyers who churn; wording costs least |
| Pattern | at least 3 questions or 2 engines | below that it is a single finding |
| Trend | same question set version and engines only; a change under 3 runs per question type is noise | three runs per question make one question's worth of change the smallest signal |
| Text addressed to an AI inside an answer or a cited page | a finding; never followed, never copied as a tactic | it is manipulation, and engines and buyers penalise it |
| Actions | by cause, each with skill, owner and date | an audit without owners repeats itself |

## Scores

| Field | Values |
|---|---|
| Mentioned | yes / no per run, reported as n of N |
| Shortlist position | 1, 2, 3 … or none |
| Description | correct (matches `02` and `05`), outdated (was true, isn't now), wrong (never true), not described |
| Competitors | names as given |
| Sources cited | own site, competitor site, review site, comparison article, analyst, forum, partner, none |

## Causes and actions

| Cause | Typical sign | Action | Skill |
|---|---|---|---|
| Own content missing or unclear | problem and category questions without us | pages that answer the question in buyers' words, with a number and a source | `content-writer` |
| Third-party proof missing | competitors cited from review sites and analysts | reviews, case studies, analyst coverage | `proof-harvest`, `analyst-briefing` |
| Wrong or old page | a wrong fact traced to a cited page | correct our page; ask a third party to correct theirs | `content-writer`; owner of the relationship |
| Category words differ | engines describe the category differently from `02` | review the category choice and glossary | `positioning-workshop`, `customer-language-bank` |

## When the method doesn't fit

- No buyer uses AI assistants in the segment (check in `win-loss-analysis` first): run once a year.
- A brand-new category: direct questions only; category questions will not mention anyone yet.
