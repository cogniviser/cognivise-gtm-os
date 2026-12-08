# Questions: adoption-expansion

## Intake

Ask once, in one message, only what the request and the files don't already say.

| Variable | Question | Options | Default if skipped |
|---|---|---|---|
| Mode | A segment, one account, or a churn review? | segment, account, churn review | segment |
| Scope | Which segment or account? | | all customers |
| Window | Which period? | | last 12 months |
| Data | Where is the customer data? | `~~CRM` export, file, pasted | required |
| Key capability | Which capability carries the main promise? | | the first pillar in `02` |

## Fields to export when there is no customer data

Per customer: go-live date, date each milestone was reached, whether the key capability is on, whether its metric is tracked, active users per week, regions or teams live and total, ARR before and after, status, renewal date, CRM reason and CS note for churn or downgrade.

## Quick questions when there is no knowledge core

1. What did customers buy you for: the one result they expect? Default: `[OPEN]`; milestones use product usage only.
2. Which capability must be in use before that result shows? Default: the most used capability, labelled an assumption.
3. Which customers should you never have sold to (size, use case)? Default: no anti-ICP check.
4. Which proof may you show customers, with written approval? Default: no proof; messages carry `[PROOF NEEDED]`.
5. What does expansion look like for you: more regions, teams, volume or products? Default: `[OPEN]`; no expansion paths.

## Gap question (one per run)

| Gap | Question | If skipped |
|---|---|---|
| Account mode, no baseline | "Is there a business case or a baseline the customer agreed to?" | results without before-and-after, said so |
| Stall cause unclear | "Can CS confirm why <customer> hasn't switched on <capability>?" | hypothesis, with how to confirm |
