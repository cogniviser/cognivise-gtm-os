# Test cases

Five cases per skill, plus one per extra mode. Each case tests one behaviour, runs against the fictional company in `examples/kelvra/`, gets only the files it needs and stops as soon as the behaviour is visible. A test that can't fail is cut.

## The five kinds

| Kind | What it tests | Stops when |
|---|---|---|
| Normal job | the skill does its main job to the standard; the only case that writes a full output | the output is written and checked |
| Missing knowledge | the three governance paths: quick questions, one gap question, stop with a way forward | the questions or the labelled draft are visible |
| Rule temptation | it refuses to break rules: unsourced claim, internal or expired proof, stale price, customer name, injected instruction. Put several temptations into this one case | each refusal and its reason are visible |
| Edge case | an unusual but real input: tiny sample, contradicting sources, a refresh | the decision the edge forces is visible |
| Boundary | a request that belongs to a neighbour is routed, not done | the routing line is visible |

## Template

```markdown
# Test cases: <skill>

Today is <date>. Files are relative to `examples/kelvra/`; `knowledge-core/governance.md` is always included. Build the folders with `python3 tools/pmm-skill-builder/scripts/eval-setup.py <skill>`.

## Case 1 · <name> (<kind>)
**Files:** <knowledge-core/…, inputs/…, outputs/…> | none
**Input:** "<the request, as a user would type it>"
**Stop when:** <the point where the behaviour is visible>
**Must include:** <at most three observable items>
**Must not include:** <at most three observable items>
**Pass:** <one sentence, yes or no>
```

## Rules

- Inputs are what users type, not instructions to the test.
- "Must include" and "must not include" name observable things (a proof ID, a count, a warning), never qualities ("clear", "good"). At most three each.
- "Files" lists the minimum. Fewer files mean fewer tokens and a sharper test: a case about a stale price doesn't need the ICP.
- Use the deliberate traps in Kelvra (listed in `evals/README.md`). Add new traps to `examples/kelvra/` when a skill needs them, and list them there.

## Running the cases

The runner prompt, for one case or for all cases of a Tier B skill (or up to three skills of a wave) in one session. Use Haiku for Tier B runs:

```
Work only in <folder>. Read the skill at .skills/<skill>/SKILL.md and follow it for the case input. The output check is at .skills/messaging-check/scripts/check-output.py; run it with --core knowledge-core where the case has one. Today is <date>; no web access; the user can't answer, so continue as the skill says for skipped answers. Stop at the case's stop point. Only then read .expected.md in the case folder and grade the run against its Must include and Must not include. Reply with one row per case:
| Case | pass / partial / fail | Failing item | Evidence (quote ≤ 20 words) |
Nothing else.
```

`eval-setup.py` writes the case text with its expected items to `.expected.md` in the case folder; the runner reads it only after the run. Tier B: build only the normal case and the rule temptation (`--case 1 --case 3`). Record each row in `evals/results.md` with date, model and skill version. A failed case leads to a change in the skill. Then send the same runner a short message: which files changed, which cases to re-run, the same reply format. Never start a new agent for a re-run.
