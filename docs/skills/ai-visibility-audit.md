# AI visibility audit: what AI assistants tell your buyers about you

Buyers ask ChatGPT, Perplexity and others before they talk to you. This skill shows whether those assistants put you on the shortlist and whether they describe you correctly. It shows which pages they rely on and what to fix first. The audit is repeatable: the same questions every quarter, three runs per question, so a change means something.

## Use it when

- you refresh the knowledge core each quarter
- you repositioned, launched, changed prices or got an analyst mention
- buyers say they "asked ChatGPT", or have never heard of you

Don't use it for SEO, for checking your own pages (`messaging-check`), for writing the content it recommends (`content-writer`), for competitor news (`competitive-radar`) or for analyst placements (`analyst-radar`).

## Before you start

1. Best with `02` (how you want to be described), `05` (what your product doesn't do) and `04` (proof, including expired quotes). Without them the skill asks five quick questions and records answers without judging them.
2. Decide which assistants your buyers use. Either let the skill run them, or paste the answers in the recording sheet it gives you.
3. Type: "Run the quarterly AI visibility audit" or "Score the AI answers I collected."

## What you get back

An audit under 800 words plus tables and the answer log, saved to `outputs/ai-visibility-audit/`:
- mention rates by question type and assistant
- wrong and outdated facts, most harmful first, each with the page the assistant cites
- patterns, and actions with owner and date
- the trend against the last run, with noise labelled

From the Kelvra example:

> | 1 | D3 · ChatGPT | "Ja, Kelvra Field bietet Abrechnung und ein Kundenportal." | wrong: no invoicing, no customer portal [05] | softwarevergleich.example | 3 of 3 |

## How it stays accurate

- Every wrong fact is checked against your knowledge core, not against memory.
- Three runs per question and assistant; a change under three runs is noise.
- The audit is labelled as a dated sample from tools that change.
- It never recommends manipulation (hidden text, text addressed to AI, fake reviews). It never puts customer data or confidential information into an assistant.

## How it learns

Expired proof that still circulates is proposed for `04`; category words that differ are proposed for `02`. The question set keeps its version, so each quarter compares with the last.

## Status

Tested: 5 of 5 cases pass on 2026-12-08 (one Haiku runner, tier B; four cases graded in a second pass that saw the criteria first). Review: 19 of 24 before fixes, not re-scored. Not yet proven with a real company. Details: `evals/results.md`.
