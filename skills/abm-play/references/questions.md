# Questions: abm-play

## Intake

Ask once, in one message, only what the request and the files don't already say.

| Variable | Question | Options | Default if skipped |
|---|---|---|---|
| Scope | Plan a quarter or one account? | quarter, one account | quarter |
| Quarter | Which quarter? | | the next one |
| Accounts | Where is the account list? | `~~CRM` view, file, pasted | required |
| Capacity | Who works the play, and how many accounts each? | named roles with counts | 2 tier 1 accounts per AE |
| Regions | Which countries? | DE, AT, CH | from the account list |
| Budget | What can the play spend? | amount | `[OPEN]` |

## Quick questions when there is no knowledge core

1. Which companies are your best customers: industry, size, and one feature that sets them apart? Default: no fit score; every account is `[OPEN]` for fit.
2. Which events make a company ready to buy (a new manager, a contract, a regulation)? Default: only signals from the account list, all scored 3 at most.
3. Who decides, who uses, who can block? Default: decision maker, champion, user, IT, procurement.
4. Which proof may you show prospects, with written approval? Default: no proof; the story carries `[PROOF NEEDED]`.
5. Who works the play, and how many accounts can each person take? Default: 2 tier 1 accounts per AE.

## Gap question (one per run)

| Gap | Question | If skipped |
|---|---|---|
| Capacity unknown | "Who works these accounts in the quarter, and how many each?" | assume 2 tier 1 accounts per AE; numbered assumption |
| Signal without a date | "When did you see <signal> at <account>?" | strength 1 |
