---
name: team-playbooks
description: Derives one-page playbooks per team (sales, marketing, customer success, product, leadership) from the approved knowledge core - what the team says and never says, the assets it uses, its recurring tasks mapped to skills and approval levels, and where it all lives in the team's own tools. The bridge from approved foundations to everyday work. Use for team playbooks, sales playbook, marketing playbook, CS playbook, rolling out the knowledge core to teams, or "how do our teams use this every day".
---

# Team playbooks

**Step 2 · Derive the foundations**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

An approved knowledge core helps no one if teams don't know what it means for their week. A playbook translates it per team: what we say, what we use, which task goes to which skill, who approves what, and where to find it.

Prerequisite: approved versions of at least 00, 01, 02 and 04, ideally the core story from `strategic-narrative`.

Read `knowledge-core/governance.md` first.

## Triggers

- After the knowledge core or the core story is approved for the first time
- After every messaging refresh (new version of 02) or a tier 1 launch
- A new team, region or tool (for example a new CRM or a Slack channel for sales questions)

## Not for

- The pitch itself → `sales-narrative`; battlecards → `battlecard-update`
- Onboarding one new person → `rep-onboarding` (it uses the sales or CS playbook)
- Setting positioning or the story → `positioning-workshop`, `strategic-narrative`

## Inputs

- The approved knowledge core and its version number
- Approved outputs: core story, pitch, battlecards, story bank, launch kits, pricing rules
- Per team: its goals from `00-company.md`, its recurring tasks (ask the team lead for the ten most frequent), the tools it works in
- The narrative inventory from `knowledge-core-setup` (how each team talks today)

## Steps

1. **Map the recurring tasks.** For each team, list the ten most frequent tasks that touch market, customers or messaging. Ask the team lead; check against calendars and CRM activity where possible.
2. **Assign a skill and a level to each task.** Which skill does it, which input it needs, which approval level applies per governance. Most everyday tasks are level 0 or 1. A task without a matching skill is a gap: note it, don't force one.
3. **Write what the team says.** In three to five lines, from 02 and the core story, in the team's context: the one-liner, the pillar that matters most for this team, the three proof points it uses most (IDs). Then the **do-not-say list** for this team: outdated claims, roadmap items, comparisons that need approval.
4. **List the assets.** Per asset: what it is for, which buying step or customer stage, owner, as-of date, where it lives. An asset without a purpose, an owner or a date is a candidate for deletion.
5. **Close the gap to their tools.** Where does the team work (CRM, Slack or Teams, the website editor, the help center)? Put the playbook and the assets there, not in a separate folder. Check findability: a team member finds any asset in under 30 seconds.
6. **Define the feedback path.** How do questions, new objections and customer quotes come back? Usually: questions to `sales-qa`, objections and deal outcomes to `win-loss-analysis`, customer feedback to `voice-of-customer`, proposed changes to `knowledge-core-refresh`.
7. **Agree on measures.** Two or three per team, tied to the goal in 00: for sales the win rate against the main alternative and the share of deals using the current pitch; for marketing the share of assets passing `messaging-check` the first time; for CS time to first value.
8. **Test with the team.** Walk two or three people through it for 30 minutes. Can they do their three most frequent tasks with it? Change what they stumble on.

## Quality rules

- One page per team. Details sit in the linked skills and assets.
- Only approved content; every playbook names the knowledge core version it is based on.
- The playbook describes the system, never rates individual people.
- Team-internal tone per `00-company.md` (for example "du" internally in German teams if 00 says so).

## Done when

- [ ] Ten recurring tasks per team, each with a skill, inputs and an approval level, or marked as a gap
- [ ] What we say, three proof IDs and a do-not-say list per team
- [ ] Every asset with purpose, owner, as-of date and location; findability tested
- [ ] Feedback path and two or three measures per team
- [ ] Tested with two or three team members; knowledge core version named

## Output

`outputs/team-playbooks/YYYY-MM-DD-<team>.md` per team:

```
# Playbook: [team] · knowledge core version [x.y]
## What we say (one-liner, pillar, three proof IDs)
## What we never say
## Recurring tasks
| Task | Skill | Input | Approval level |
## Assets
| Asset | For (buying step or stage) | Owner | As of | Where |
## Where this lives in our tools
## Feedback path
## Measures
## Gaps (tasks without a skill, missing assets)
```

## Works with

- **Builds on:** the approved knowledge core, `strategic-narrative`, `sales-narrative`, `battlecard-update`, `story-bank`, `launch-kit`, `pricing-packaging`; the narrative inventory from `knowledge-core-setup`; also `knowledge-core-refresh`, `pmm-navigator`, `founding-pmm-plan`, `gtm-strategy`, `narrative-design`.
- **Hands off to:** `rep-onboarding` (sales and CS playbooks), `sales-qa`, `deal-coach`, `content-writer`, `adoption-expansion` (the everyday tasks); gaps and feedback to `knowledge-core-refresh`.

## Approval

**Level 2:** PMM lead with the team lead. Run the Compass first (quick check with `messaging-check`).

---
Inspired by the publicly described practice of sales playbooks and by `buying-journey-enablement` (deanpeters/Product-Manager-Skills, ideas only: assets mapped to buying steps, owner and date per asset), `sales-enablement` (sidchaudhary/gtm-skills, MIT: findability first) and `sales-enablement` (LeadMagic/gtm-skills: assets by stage). Our own structure and wording.
