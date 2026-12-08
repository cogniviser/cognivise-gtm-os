# Method: analyst-briefing

## Where it comes from

| Source | License | What we use | Accessed |
|---|---|---|---|
| Gartner, Vendor Briefings pages (gartner.com/en/contact/vendor-briefings) | public web page, ideas only | a briefing is on the record and flows from vendor to analyst; analysts ask clarifying questions only and feedback plays no part; typically 45 minutes with one or two analysts; tell the core story in under five minutes; scheduled on interest, not on fees | 2026-12-08 |
| Gartner Office of the Ombuds, "How Gartner Experts Work With Vendors" (2025-06-30) | public web page, ideas only | advice for vendors comes through inquiry, a client service; analysts don't give feedback on briefing materials or discuss scores | 2026-12-08 |
| Forrester, Analyst Briefings FAQ and vendor relations page | public web page, ideas only | no fee; client status not considered; slots of 30 or 60 minutes; no NDA, so share nothing you wouldn't share without one; one request per topic | 2026-12-08 |
| Forrester, Wave methodology and participation policy | public web page, ideas only | analysts decline client engagement on an evaluation in progress; vendors must not coach references during a Wave | 2026-12-08 |
| Forrester blog, tips for analyst briefings | public web page, ideas only | most briefings are 30 minutes; important points first, demo, room for questions | 2026-12-08 |
| IIAR best-practice summaries on running a briefing and on inquiries (analystrelations.org) | public summaries, ideas only (papers are member-only and not used) | inquiries are under-used for specific decisions; internalise what you learn | 2026-12-08 |
| mohitagw15856/pm-claude-skills `analyst-relations-brief` | MIT | the kit: one message, demo mapped to criteria, hard questions, follow-up | 2026-11 |

The method fits B2B software in DACH because analyst coverage there is thin and mixed: one or two global firms that cover suites, and local houses that buyers in manufacturing actually read. A small vendor gets few sessions, so each one must change one thing in the analyst's view and produce decisions at home.

## The decisions

| Situation | Rule | Why |
|---|---|---|
| Briefing or inquiry | briefing = we inform, on the record, free; inquiry = we ask, client contract only | the firms run them as different services; a feedback question in a briefing goes unanswered |
| Not a client, but the user wants the analyst's view | plan a briefing; turn the questions into "what we listen for" | the analyst's clarifying questions are the feedback a non-client gets |
| Evaluation of our market running at this firm | stop the kit; route to `analyst-evaluation` and check the firm's quiet-period rules | during an evaluation, contact follows the evaluation's own schedule and rules |
| `06` older than 90 days | one gap question on coverage before booking | analysts change coverage and reports get renamed; a briefing with the wrong analyst is wasted |
| Objective | one change in the analyst's view, never a placement | placements are the analyst's call; implying otherwise breaks governance rule 7 and the firms' policies |
| One message | at most 25 words, from the `02` one-liner | the analyst remembers one sentence; it must match what sales and the website say |
| Slot | default 30 minutes; plan for the slot confirmed | Forrester gives 30 or 60, Gartner typically 45; planning for 60 and getting 30 cuts the demo |
| Core story | under 5 minutes | Gartner asks for it; the rest of the slot depends on it landing |
| Questions | at least a third of the slot | questions show what the analyst doubts; a full agenda hides it |
| Analyst's terms | map ours to theirs from public research, with date accessed | the analyst files us under their category; our words alone don't get filed |
| Criterion without evidence | list it as a gap; no demo, no claim | analysts check with customers; an unbacked claim costs credibility |
| Proof | approved, not expired, not internal | the briefing is on the record and may be quoted |
| Reference customers | only with recorded consent for analyst contact | analysts call references; an unprepared customer is a risk to both |
| Roadmap "may be named" | as direction, no date unless `05` gives one | a missed date in published research lasts longer than the release |
| Roadmap "NDA only" | stays out of a briefing | on the record; some firms sign no NDAs |
| Company numbers not in `04` | leadership decides before the session, with a recommendation | revenue, retention and funding are leadership's call (`00` decision rights) |
| Competitors | name their strengths from `03`; never disparage | analysts hear the competitor next week; fairness is checked |
| Follow-up | within 2 working days unless agreed otherwise; only approved material | late or new material undoes the session |
| Analyst view after a session | one source = a signal; a pattern needs a second analyst, win/loss or calls | governance: one source never carries a main claim |
| Positioning change suggested by an analyst | proposal to `positioning-workshop` with the evidence | positioning is a Level 3 decision on buyer evidence, not on one opinion |
| Something said that broke a rule | record it, no repeat in writing, owner informed | a correction plan limits the damage; silence repeats it |

## Order of work

1. Session and freshness first — the wrong analyst or a running evaluation changes everything else.
2. Objective and one message — every later section serves them.
3. Analyst's terms — the storyline and demo are built in them.
4. Storyline, then proof, then demo — the story decides which proof and which demo moments matter.
5. Hard questions and roadmap rules — they protect what the story says.
6. Logistics and follow-ups last — they depend on who says what.

## Storyline (30-minute default)

| Section | Minutes | What it holds |
|---|---|---|
| Who we are, one message | 3 | company in one line, the one message, what is new since the last session |
| Market view and how buyers buy | 3 | the shift from `07` with its source; the buying trigger |
| Where we fit and where we don't | 2 | segment, alternatives, what we don't do |
| Differentiation with proof | 4 | at most three pillars, each with a proof ID |
| Demo | 5 | at most three moments, each tied to a criterion |
| Direction and traction | 3 | "may be named" roadmap as direction; customer count with date |
| Questions | 10 | at least a third |

For 45 minutes: questions 15, demo 8, the rest in proportion. For 60: questions 20, demo 12.

## Hard-question topics

Pricing and packaging; size and traction; product limits; competitors and where they win; churn and retention; funding and ownership; references; geography and languages; partners and integrations; roadmap. The ten together cover what analysts usually ask a small vendor and what they check with customers.

## Feedback labels

| Label | Meaning | Weight |
|---|---|---|
| Clarifying question | the analyst asked to understand | shows doubt or interest; count across sessions |
| Stated view | an opinion, from an inquiry or volunteered | one source: signal |
| Fact shared | a date, threshold or market fact | check and date before use |
| Commitment | something we promised | owner and due date; checked before sending |
| Rule break | a speaker said what the kit ruled out | correction plan |

## When the method doesn't fit

- The firm is running an evaluation of our market: `analyst-evaluation`.
- No analyst our buyers read: `analyst-radar` decides whether a session is worth it.
- The company has no approved positioning: `positioning-workshop` first.
