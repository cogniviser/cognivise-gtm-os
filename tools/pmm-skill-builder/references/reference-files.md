# Reference files

Reference files hold what a step needs only sometimes: the method in depth, question banks, the output format, the pitfalls. The SKILL.md stays short; a step loads a file with "read `references/<file>.md` now". Every rule in a reference file has a one-line reason.

## method.md

The decisions the method makes for the user.

```markdown
# Method: <skill>

## Where it comes from
<Method and source, license. One paragraph on why this method fits B2B software in DACH.>

## The decisions
| Situation | Rule | Why |
|---|---|---|
| <fewer than 5 deals against a competitor> | <write a quick dismiss, not a card> | <patterns from fewer cases mislead> |

## Order of work
1. <…> — <why this comes first>

## Thresholds
| Measure | Threshold | Source or reason |
|---|---|---|

## When the method doesn't fit
<Cases where the user should use another skill or approach.>
```

## questions.md

```markdown
# Questions: <skill>

## Quick questions when the knowledge core is missing (at most five, one message)
1. <question> — default if skipped: <…>

## Intake variables
| Variable | Question | Options | Default |
|---|---|---|---|

## Interview or discovery questions (if the skill runs conversations)
| Goal | Question | Follow-up |
|---|---|---|
```

## format.md

The output template, then the same template filled for Kelvra. The filled version shows tone, length and evidence tags; it must pass the output check.

```markdown
# Format: <skill>

## Template
<the structure with field guidance, word limits per block>

## Example (Kelvra, fictional)
<the filled output>

## Delivery
| Channel | Shape | Limit |
|---|---|---|
| file | as above | <n> words |
| team chat | first block only, link to the file | 120 words |
```

## gotchas.md

The mistakes an agent or a person makes with this job, and the counter-move.

```markdown
# Gotchas: <skill>

| Mistake | Why it happens | What to do instead |
|---|---|---|
| <presenting a CRM loss reason as the truth> | <reps pick the easiest field value> | <treat it as a hypothesis until a buyer or a call confirms it> |
```

Collect gotchas from: failed test cases, practice tests, the method's own warnings, and the learning log `outputs/skill-sessions.md`.

## rubric.md (when the skill scores something)

A scoring table with levels and observable evidence for each level, so two people would give the same score.
