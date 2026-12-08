# Format: ai-visibility-audit

Internal language from `00-company.md` (without it, the language of the request). Answers are quoted as given, in their language. Under 800 words outside the tables. The answer log goes into a separate CSV next to the audit, with the columns from `questions.md`.

## Template

```markdown
Skill: ai-visibility-audit · Date: YYYY-MM-DD · Status: Draft
Sources: <question set version, answer log with run dates, last audit, knowledge-core files>
Compass: <yes | no on question …>
Approval: Level 2 · <open | name, date>

# AI visibility audit · question set v<n> · as of <date>

## Summary
<"A dated sample from <engines> on <date> (<mode>, <n> runs per question), not a measurement of the market." Then the two or three findings that matter most, the most harmful wrong fact first.>

## Mention rate by question type and engine
| Type | <engine 1> | <engine 2> | All |
(n of N runs)

## Wrong and outdated facts, by harm
| # | Question · engine | Answer (as given) | Check [02 / 04 / 05] | Source cited | Runs |

## Patterns
<each with the questions and engines it rests on; at least 3 questions or 2 engines>

## Actions
| Cause | Action | Skill | Owner | Date |

## Trend since the last run
<same set version and engines, or "baseline run, no trend">
| Type | Last | Now | Change (noise if under 3 runs) |

---
## Method note · Assumptions · Open questions · Proposed changes to the knowledge core
```

## Example (Kelvra, fictional)

`examples/kelvra/outputs/ai-visibility-audit/2026-12-08-ai-visibility.md`, from `inputs/ai-answers-2026-12.csv`. Excerpt:

```markdown
| 1 | D3 · ChatGPT | "Ja, Kelvra Field bietet Abrechnung und ein Kundenportal." | wrong: no invoicing, no customer portal [05] | softwarevergleich.example | 3 of 3 |
```
