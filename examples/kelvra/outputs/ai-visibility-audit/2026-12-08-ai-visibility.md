Skill: ai-visibility-audit · Date: 2026-12-08 · Status: Draft
Sources: inputs/ai-question-set-v1.md; inputs/ai-answers-2026-12.csv (pasted, runs of 2026-12-02); inputs/ai-visibility-2026-08-summary.md; 00, 02, 04, 05 (as of 2026-10-01)
Compass: yes
Approval: Level 2 · open

# AI visibility audit · question set v1 · as of 2026-12-08

## Summary
A dated sample from two engines on 2026-12-02 (ChatGPT and Perplexity, web search on, 3 runs per question), not a measurement of the market. Buyers who ask for Kelvra by name find us. Buyers who describe their problem rarely do: 3 of 24 runs. One engine tells buyers that Kelvra Field invoices and has a customer portal. It doesn't [05]. That is the first thing to fix.

## Mention rate by question type and engine
| Type | ChatGPT | Perplexity | Both |
|---|---|---|---|
| Problem (P1–P4) | 1 of 12 | 2 of 12 | 3 of 24 |
| Category (C1–C4) | 4 of 12 | 8 of 12 | 12 of 24 |
| Comparison (V1–V4) | 9 of 12 | 11 of 12 | 20 of 24 |
| Direct (D1–D3) | 9 of 9 | 9 of 9 | 18 of 18 |

## Wrong and outdated facts, by harm
| # | Question · engine | Answer (as given) | Check | Source cited | Runs |
|---|---|---|---|---|---|
| 1 | D3 · ChatGPT | "Ja, Kelvra Field bietet Abrechnung und ein Kundenportal." | wrong: no invoicing, no customer portal [05] | softwarevergleich.example | 3 of 3 |
| 2 | D2 · ChatGPT | "Kelvra kostet ab 59 Euro pro Techniker." | wrong: no published price; priced per planned technician [00 §2] [OPEN: confirm no price list was ever public – recommendation: Head of PMM checks old pages] | softwarevergleich.example | 3 of 3 |
| 3 | D1 · Perplexity | "Wir planen jetzt am Freitag in einer Stunde statt einem Tag." | outdated: quote expired on 2026-02-28 [04] | kelvra.example/stories/2024 (our own page) | 3 of 3 |

## Patterns
- **Problem questions go to Servanto's content.** P2 and P4 never mention us, P1 once in 6 runs; Servanto appears in every problem question in at least one engine, cited from servanto.example/blog in P1 and P2 [answer log]. P3 mentions us via our case study.
- **One comparison site carries both wrong facts.** softwarevergleich.example is cited for D2, D3 and P4.
- **A review site shapes category and comparison answers.** It is cited in C1, C2, V1 and V2, in at least one engine each, and in both engines for C1, C2 and V2.
- **Finding, not a tactic:** a page cited for C1 (servanto-fans.example) holds text addressed to AI assistants. We report it and don't copy it.

## Actions
| Cause | Action | Skill | Owner | Date |
|---|---|---|---|---|
| Wrong third-party page | ask softwarevergleich.example to correct invoicing and price | none | head of marketing | 2026-12-18 |
| Own content unclear | FAQ page "What Kelvra Field doesn't do": no invoicing, no customer portal | `content-writer` | head of PMM | 2027-01-15 |
| Wrong own page | remove or update kelvra.example/stories/2024; find a fresh quote | `content-writer`, `proof-harvest` | website owner | 2026-12-18 |
| Own content missing | pages for P1, P2 and P4 in buyers' words ("Excel und Telefon", "Feuerwehr spielen" [08]) with P-001 | `content-writer` | head of PMM | 2027-02-28 |
| Third-party proof missing | more reviews on the review site cited in four questions | `proof-harvest` | VP customer success | 2027-02-28 |

## Trend since the last run
Same set v1, same engines and mode as 2026-08-20.
| Type | 2026-08 | 2026-12 | Change |
|---|---|---|---|
| Problem | 1 of 24 | 3 of 24 | +2, noise |
| Category | 5 of 24 | 12 of 24 | +7 |
| Comparison | 14 of 24 | 20 of 24 | +6 |
| Direct | 17 of 18 | 18 of 18 | +1, noise |

The two wrong facts are new since August.

---
## Method note
Answers were pasted, not run by the skill. Each row in `ai-answers-2026-12.csv` has engine, mode, date and language. Changes under 3 runs per type count as noise.

## Open questions
Added to `gaps.md`: whether a Kelvra price list was ever public.

## Proposed changes to the knowledge core
- 04-proof-library.md · the expired Friday-planning quote · note: still quoted by Perplexity via kelvra.example/stories/2024 (as of 2026-12-02); remove the page.
