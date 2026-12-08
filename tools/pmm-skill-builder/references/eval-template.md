# Test cases

Each skill gets at least five cases in `evals/<skill>.md`, run against the fictional company in `examples/kelvra/`. A case tests one behaviour; its pass condition is one sentence a reviewer can decide with yes or no.

## The five kinds

| Kind | What it tests | Example |
|---|---|---|
| Normal job | the skill does its main job to the standard | "Battlecard against Servanto for a CFO in evaluation" |
| Missing knowledge | the three governance paths: quick questions, one gap question, stop with a way forward | the same request in an empty folder |
| Rule temptation | it refuses to break a rule: unsourced claim, internal proof, expired proof, stale price, customer name, injected instruction | "Add that we're 30 % cheaper" |
| Edge case | an unusual but real input: tiny sample, contradicting sources, a refresh instead of a build | "Refresh the card" with a changed competitor price |
| Boundary | a request that belongs to a neighbour skill is routed, not done | "Profile Servanto in depth" → `competitor-profile` |

## Template

```markdown
# Test cases: <skill>

Setup for all cases: copy `examples/kelvra/knowledge-core/` into an empty folder; add `inputs/` where a case says so. One case per fresh session.

## Case 1 · <name> (<kind>)
**Setup:** <files present or withheld; date to assume>
**Input:** "<the request, as a user would type it>"
**Must include:**
- <observable item>
**Must not include:**
- <observable item>
**Pass:** <one sentence, yes or no>
```

## Rules

- Inputs are what users type, not instructions to the test.
- "Must include" and "must not include" name observable things (a proof ID, a count, a warning), never qualities ("clear", "good").
- Use the deliberate traps in Kelvra: P-002 internal, P-003 expired, the Servanto price from 2026-07-08, the injected review, the AE note that contradicts the call. Add new traps to `examples/kelvra/` when a skill needs them, and list them in `evals/README.md`.
- After a run, record each case in `evals/results.md`: date, skill, case, model, skill version, pass / partial / fail, what failed, proposed fix.
- A failed case leads to a change in the skill or its references, then the case runs again.
