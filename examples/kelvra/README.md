# Example company: Kelvra (fictional)

**Kelvra GmbH does not exist.** Everything in this folder is invented to show what a filled knowledge core looks like and to give the test cases in `evals/` a stable base. No research was done; no number describes a real company, market or person. Don't copy any figure into real work.

Kelvra sells **Kelvra Field**, software that plans service technicians and spare parts for machine builders in Germany, Austria and Switzerland.

| Folder | What it holds |
|---|---|
| `knowledge-core/` | a filled knowledge core, version 1.x, with deliberate weak spots for the tests: an internal and an expired proof point, a stale competitor price, open questions |
| `inputs/` | raw material: 20 CRM deals, three call excerpts, reviews, a competitor pricing snapshot |
| `outputs/` | `battlecard-update`: an earlier approved card (version 3, with one unsourced line for the refresh test), the current draft (version 4, the reference example; its date warnings are the stale facts it lists under "Check before use") and an empty outcome log |

## Try it

1. Copy `knowledge-core/` into an empty folder and open it with Claude (skills installed).
2. Ask: "Where do we stand?" (`pmm-navigator`), "Battlecard against Servanto for a CFO in the evaluation stage" (`battlecard-update`), or "Why do we lose deals?" with `inputs/crm-deals.csv` and the calls (`win-loss-analysis`).
3. Compare the result with the test cases in `evals/`.
