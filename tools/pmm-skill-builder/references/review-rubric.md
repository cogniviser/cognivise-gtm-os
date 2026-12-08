# Review rubric

Twelve criteria, each scored 0, 1 or 2. A skill meets the standard at 20 of 24 with no criterion at 0. The reviewer reads only the skill package, its tests and Kelvra, not how it was made.

| # | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Purpose and triggers | topic description | purpose clear, examples invented | reader, moment and result named; 4–6 real requests, EN and DE, with an edge case |
| 2 | Boundaries | no "Not for" | "Not for" without routing | every neighbour named with the skill to use; no overlap found |
| 3 | Intake | asks open questions one by one | variables without defaults | variables with defaults, asked once; at most five quick questions |
| 4 | Knowledge-core contract | "read the knowledge core" | files named | files and sections to read, sections it may propose to change, missing-knowledge path |
| 5 | Steps | topics ("analyse X") | actions without rules | named steps with rules and thresholds; references loaded where needed |
| 6 | Method depth | none | method named | decisions, order, thresholds and limits in `method.md`, each with a reason |
| 7 | Output | "a document" | structure given | structure, word limit, channel, filled Kelvra example that passes the check |
| 8 | Evidence and governance | sources optional | sources asked for | source and date rules, approved proof only, freshness, fair to competitors, approval level |
| 9 | Pitfalls | none | listed | `gotchas.md` with cause and counter-move, fed by tests and practice |
| 10 | Quality gate | vague | some binary checks | at least six binary checks covering the key rules |
| 11 | Tests | none | fewer than five or not run | at least five kinds, run, results recorded, failures fixed |
| 12 | Usability for humans | no page | page without status | page with use, setup, excerpt, learning and honest status |

## Report

```
Skill: <name> · score <n>/24 · meets standard: yes | no
| # | Score | Evidence (file and line) | Fix |
```
