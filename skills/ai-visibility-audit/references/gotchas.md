# Gotchas: ai-visibility-audit

| Mistake | Why it happens | What to do instead | Seen in |
|---|---|---|---|
| A capability the engine claims taken as harmless | it sounds positive | check `05`; a false capability is the most harmful finding | Kelvra D3 (invoicing) |
| A price in an answer accepted | it looks precise | check whether we publish prices; trace the cited page | Kelvra D2 |
| An old quote in an answer ignored | it is "only" a quote | check `04`; expired proof still circulating goes to `proof-harvest` | Kelvra D1 |
| A trend from one run | the number moved | same set version and engines, three runs; under 3 runs per type is noise | method |
| Hidden text for AI recommended because a competitor seems to use it | it looks like it works | report it as a finding; never copy it | Kelvra C1 cited page |
| A question set rebuilt each quarter | new questions seem better | keep the version; add a labelled block | method |
| Direct questions counted in the overall mention rate | they mention us almost always | report by question type | method |
| Confidential data typed into an engine | testing a realistic question | use public facts only | method |
