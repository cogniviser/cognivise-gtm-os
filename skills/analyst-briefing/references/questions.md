# Questions: analyst-briefing

## Intake

Ask once, in one message, only what the request and the files don't already say. A skipped answer takes the default and becomes a numbered assumption.

| Variable | Question | Options | Default if skipped |
|---|---|---|---|
| Firm and analyst | Which firm and which analyst? | | the analyst with the highest buyer evidence in `06` |
| Mode | Briefing, inquiry or a review of a session that happened? | briefing, inquiry, review | briefing; review when notes are attached |
| Client status | Do we have a contract with this firm that includes inquiry? | yes, no | no; no inquiry is planned |
| Slot | How long is the confirmed slot? | 30, 45, 60 minutes | 30 |
| Date | When is the session? | | `[OPEN]`; follow-up dates are relative |
| Report in play | Which report or research topic is this about? | | the one named in `06` |
| Speakers | Who speaks for us? | | one leader and one product owner; PMM takes notes |
| Company numbers | Which company numbers may we share (revenue, growth, retention, funding)? | | customer count, employees, founding year and HQ; the rest under "Leadership decides" |

## Quick questions when `06` or the public research is missing (at most five, one message)

1. Which analyst, and what have they published on our market in the last 12 months? Default: no term mapping; the kit uses `02` terms and marks the mapping `[OPEN]`.
2. What should the analyst think differently after the session? Default: "understands where we fit and where we don't".
3. Have we briefed this analyst before, and what did they ask? Default: first session; the kit includes a company introduction.
4. Which three things do you want them to see in the product? Default: the three pillars in `02`.
5. Which customers have agreed to talk to analysts? Default: none; references `[OPEN]` and handed to `proof-harvest`.

## Gap question when `06` is stale

"Does <analyst> still cover <topic> at <firm>? `06` was last reviewed on <date>." If skipped: the kit says "check coverage before booking" at the top, and the question goes to `gaps.md`.

## Hard questions to prepare (Step 7)

| Topic | What analysts usually ask | Where the answer comes from |
|---|---|---|
| Pricing | model, typical deal size, how you compare | `00` §2; list price only if public, else "Leadership decides" |
| Size and traction | customers, growth, employees | `00` with date; growth only after leadership decides |
| Limits | what the product doesn't do | `05` limits, said plainly |
| Competitors | who you meet, where they win | `03`, their strengths first |
| Churn and retention | gross and net retention | `00` goals or `[OPEN]`; leadership decides |
| Funding and ownership | investors, runway | `00` or "Leadership decides" |
| References | who will talk to us | `04` with consent for analyst contact, else `[OPEN]` |
| Geography | regions, languages, plans to expand | `00` strategy, "where we don't play" |
| Partners and integrations | ecosystem, ERP | `05` capabilities; partner share from `00` |
| Roadmap | what's next | `05` rules: "may be named" only |

## Inquiry questions (Step 10)

At most five for 30 minutes. Each question has a decision it informs and what we do with each likely answer.

| Decision | Example question | If yes / if no |
|---|---|---|
| Positioning | "When buyers in manufacturing shortlist service planning, which category do they search under?" | adopt their term in `02` as a proposal / keep ours, add theirs to the glossary |
| Product | "Which capability do buyers in this segment ask about most that specialists lack?" | brief to product with n / no action |
| GTM | "Do buyers in Austria and Switzerland shortlist through the same channels as in Germany?" | one plan for DACH / separate plan per country |
| Proof | "What evidence convinces you of a first-time-fix claim?" | ask `proof-harvest` for that form / keep current proof |
| Coverage | "Which research are you planning on this topic in the next 12 months?" | update `06` and `analyst-radar` / none |

Never ask about our placement, score or what it takes to be placed; analysts don't discuss scores, and the question implies influence.
