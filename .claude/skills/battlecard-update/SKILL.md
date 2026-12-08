---
name: battlecard-update
description: Creates or updates a one-page battlecard against a competitor, based on the competitor profile, the radar and win/loss evidence. Use for a battlecard, a competitive comparison for sales, or "how do we win against X".
---

# Battlecard update

Read `knowledge-core/governance.md` first.

## Triggers

After a high-relevance radar signal, after the monthly win/loss review, or on request.

## Inputs

- `knowledge-core/03-competitors/<name>.md`
- Latest outputs in `outputs/competitive-radar/` and `outputs/win-loss-analysis/`
- `02-positioning-messaging.md`, `04-proof-library.md`
- The previous battlecard, if any

## Steps

1. What changed since the last version? Update only those parts.
2. Build the battlecard in the fixed structure below, one page at most.
3. Derive "When we win" from win/loss evidence only.
4. Answer the competitor's claims briefly and with proof; add discovery questions.
5. Flag traps: statements sales should **not** make (unprovable, legally sensitive).
6. **Landmines:** two or three discovery questions that surface a weakness of the competitor honestly, without naming it, because they are about the buyer's needs.
7. **Set an expiry date** (default three months, or the next major release of either side) and list what would trigger an earlier update.

## Quality rules

- Fair and fact-based, no disparagement.
- Every statement about the competitor has a source and a date.
- Readable in two minutes.

## Output

`outputs/battlecard-update/YYYY-MM-DD-<competitor>.md`

```
# Battlecard: [us] vs. [competitor] · as of [date] · version [n]
## In 30 seconds
## When we win (evidence)
## When we lose (honestly)
## Their strengths, and how we handle them
## Objections and answers
| They say | We say | Proof |
## Discovery questions that surface our strengths (landmines)
## Don't say
## Changes since the last version
## Valid until · update triggers
```

## Works with

- **Builds on:** `competitor-profile`, `competitive-radar` and `win-loss-analysis`.
- **Hands off to:** `deal-coach`, `sales-qa`, `rep-onboarding`, `sales-narrative` (objections).

## Approval

**Level 2:** PMM lead. Run the Compass first (quick check with `messaging-check`). Then distribute through the enablement tool or CRM.
