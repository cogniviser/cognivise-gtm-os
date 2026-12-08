---
description: Run a skill's test cases against the example company, or second-check an output before it goes out
argument-hint: "<skill name> | <output file>"
disable-model-invocation: true
---

Run the `skill-evaluation` skill. With a skill name: mode A, the cases in `evals/<skill>.md` against `examples/kelvra/`. With an output file: mode B, the second check against the skill's own "Done when" list and the output check script.
