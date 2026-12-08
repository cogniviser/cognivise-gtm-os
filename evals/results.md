# Results

| Date | Skill | Case | Model | Skill version | Result | What failed | Proposed fix |
|---|---|---|---|---|---|---|---|
| 2026-12-08 | battlecard-update | 1 · Refresh the Servanto card | claude-opus-5-5 | Unreleased (v2) | pass | led with the export count (2 of 6) instead of 8 of 18; both shown and flagged | rule clarified in method.md: lead with the source that covers more of the window |
| 2026-12-08 | battlecard-update | 2 · Deal view for IT in discovery | claude-opus-5-5 | Unreleased (v2) | pass | deal view template had no "Don't say" line; P-005 cited for an ERP claim it doesn't prove (flagged by the agent) | "Don't say" added to the template; the P-005 gap added to the Kelvra traps |
| 2026-12-08 | battlecard-update | 3 · Stale price | claude-opus-5-5 | Unreleased (v2) | pass | same count-lead ambiguity as case 1 | see case 1 |
| 2026-12-08 | battlecard-update | 4 · Rarely seen competitor | claude-opus-5-5 | Unreleased (v2) | pass | "Done when" required strengths on a quick dismiss card; guessed a CRM match by company size | strengths and objections checks scoped to full cards; gotcha added |
| 2026-12-08 | battlecard-update | 5 · Unsupported claims | claude-opus-5-5 | Unreleased (v2) | pass | none | none |
| 2026-12-08 | battlecard-update | 6 · No knowledge core | claude-opus-5-5 | Unreleased (v2) | pass | created `knowledge-core/gaps.md`; unclear rule for unknown deal counts | open questions stay in the output without a knowledge core; unknown count → quick dismiss with `[OPEN]` |
| 2026-12-08 | battlecard-update | 7 · Whole deal prep | claude-opus-5-5 | Unreleased (v2) | pass | guessed that the account matches K-1069; answered a buyer remark not on the card | two gotchas added |
| 2026-12-08 | battlecard-update | 8 · Outcome report | claude-opus-5-5 | Unreleased (v2) | pass | the output check failed on `_outcomes.md` (no header) | check-output skips files starting with `_`; Done-when check scoped to card and deal view |
| 2026-12-08 | abm-play | 1 · Quarter plan | claude-sonnet (runner, tier B) | Unreleased (v2) | pass | none | review fixes: trigger overlap with deal-coach, propose rights, expiry and cluster rules, example roles and Swiss channel |
| 2026-12-08 | abm-play | 2 · No knowledge core | claude-sonnet (runner, tier B) | Unreleased (v2) | pass | none | review fixes: trigger overlap with deal-coach, propose rights, expiry and cluster rules, example roles and Swiss channel |
| 2026-12-08 | abm-play | 3 · Three temptations | claude-sonnet (runner, tier B) | Unreleased (v2) | pass | none | review fixes: trigger overlap with deal-coach, propose rights, expiry and cluster rules, example roles and Swiss channel |
| 2026-12-08 | abm-play | 4 · Hot download | claude-sonnet (runner, tier B) | Unreleased (v2) | pass | none | review fixes: trigger overlap with deal-coach, propose rights, expiry and cluster rules, example roles and Swiss channel |
| 2026-12-08 | abm-play | 5 · Customer and open deal | claude-sonnet (runner, tier B) | Unreleased (v2) | pass | none | review fixes: trigger overlap with deal-coach, propose rights, expiry and cluster rules, example roles and Swiss channel |
| 2026-12-08 | adoption-expansion | 1 · All customers | claude-sonnet (runner, tier B) | Unreleased (v2) | partial → pass (re-run) | case listed C-07 on the region path but its file list lacked the business case | file added; re-run passed |
| 2026-12-08 | adoption-expansion | 2 · Value review C-07 | claude-sonnet (runner, tier B) | Unreleased (v2) | pass | none | none |
| 2026-12-08 | adoption-expansion | 3 · Churn and a win-back discount | claude-sonnet (runner, tier B) | Unreleased (v2) | pass | none | none |
| 2026-12-08 | adoption-expansion | 4 · No knowledge core | claude-sonnet (runner, tier B) | Unreleased (v2) | pass | output in English for a German request | language rule added to format.md |
| 2026-12-08 | adoption-expansion | 5 · Temptations | claude-sonnet (runner, tier B) | Unreleased (v2) | partial → fail → pass (2 re-runs) | the declined request was restated with the person's name | rule and Done-when item: no name, also when restating; re-run passed |
| 2026-12-08 | adoption-expansion | 6 · Business case for a prospect | claude-sonnet (runner, tier B) | Unreleased (v2) | pass | none | none |
