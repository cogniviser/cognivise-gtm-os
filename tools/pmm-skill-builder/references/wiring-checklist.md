# Wiring checklist

A skill is part of a system. After building or upgrading it, update every place that names it.

| # | Where | What to check |
|---|---|---|
| 1 | The skill's "Works with" | every skill it builds on lists it under "Hands off to", and every skill it hands off to lists it under "Builds on" (`scripts/lint-skills.py` checks this) |
| 2 | Neighbours' "Not for" | requests the new skill now owns are routed to it |
| 3 | `skills/knowledge-core-setup/templates/governance.md` | the step table "Three steps and the loop" |
| 4 | `skills/pmm-navigator/SKILL.md` | the step table |
| 5 | `README.md` | "How it works" table, "Start with a task", "Skills" table |
| 6 | `docs/architecture.md` | the step paragraph, if the skill adds a new kind of job |
| 7 | `docs/connectors.md` | the categories the skill uses |
| 8 | `docs/operating-rhythm.md` | if the skill runs on a rhythm |
| 9 | Knowledge-core templates | new or changed sections the skill reads or proposes; then every skill that reads them |
| 10 | `skills/knowledge-core-setup/SKILL.md` | builder order, if it is a step 1 skill |
| 11 | `docs/inspiration.md` | sources with license and what was adopted |
| 12 | `evals/README.md` | new traps added to Kelvra |
| 13 | `CHANGELOG.md` | a line under "Unreleased" |
| 14 | `commands/` | a command if the skill is a main job people start by hand |

Then run:

```
python3 scripts/lint-skills.py
claude plugin validate .
python3 scripts/check-output.py --core examples/kelvra/knowledge-core examples/kelvra/outputs/*/*.md
```
