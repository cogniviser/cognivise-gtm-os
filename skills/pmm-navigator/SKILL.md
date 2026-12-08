---
name: pmm-navigator
description: Shows where a company stands in the three steps - build the knowledge core, derive the foundations, use them every day - and which skill to run next. Reads the knowledge core and outputs, reports what exists, what is approved, what is stale and what is missing, and routes a request to the right skill. Use for "where do we start", "what's next", "which skill do I need", "status of our knowledge core", or when a request doesn't name a skill.
---

# PMM navigator

**Across all steps · Orientation**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

The skills work in three steps and a loop. This skill tells you where you are, what is missing and which skill comes next. It reads, it doesn't write content.

## The three steps

| Step | What happens | Skills |
|---|---|---|
| Before step 1 · Diagnose | Does the GTM foundation hold? Who owns what? | `foundation-check`, `founding-pmm-plan` |
| **1 · Build the knowledge core** | Capture what the company knows about its market, buyers, competitors, product and proof, with sources | `knowledge-core-setup`, `company-voice-profile`, `market-landscape`, `product-intake`, `customer-research`, `customer-language-bank`, `icp-builder`, `competitor-profile`, `proof-harvest`, `analyst-radar` |
| **2 · Derive the foundations** | Turn the knowledge into approved decisions and assets for every team | `positioning-workshop`, `strategic-narrative`, `narrative-design`, `gtm-strategy`, `pricing-packaging`, `sales-narrative`, `battlecard-update`, `objection-library`, `story-bank`, `customer-story`, `launch-kit`, `team-playbooks` |
| **3 · Use it every day** | Teams apply it to everyday tasks, on their own and within the approved story | `deal-coach`, `business-case-narrative`, `sales-qa`, `content-writer`, `messaging-check`, `persona-message-test`, `market-moment-campaign`, `abm-play`, `thought-leadership`, `rep-onboarding`, `partner-enablement`, `adoption-expansion`, `analyst-briefing`, `analyst-evaluation` |
| **Learn** | What teams learn flows back and keeps the knowledge current | `win-loss-analysis`, `voice-of-customer`, `competitive-radar`, `ai-visibility-audit`, `pmm-impact-review`, `knowledge-core-refresh` |
| Across all steps | Status, routing, testing the skills | `pmm-navigator`, `skill-evaluation` |

## Triggers

- The start of a project, or "where do we start?"
- "What should we do next?" or "what's the state of our knowledge core?"
- A request that doesn't name a skill and could fit several

## Not for

- The diagnosis of the GTM foundation itself → `foundation-check`
- Doing the work of any step → the skill it recommends

## Steps

1. **Route a request, if there is one.** Match it to a step and a skill using the table above and each skill's "Not for" section. If two skills fit, name both and say which comes first. Then hand over; don't run the status check.
2. **Read the state.** For each file in `knowledge-core/` (00–09, governance, gaps): exists, version, approved or draft, date of last change, open items (`[OPEN]`), volatile facts older than 90 days (prices: 30), expired proof. For step 2: which approved outputs exist (core story, pitch, battlecards per main competitor, story bank, playbooks per team) and their date. For step 3 and the loop: outputs in the last 30 days per skill, the date of the last `knowledge-core-refresh`, and the number of open questions in `gaps.md`.
3. **Rate each step.** In place / partly / missing, with the evidence. Step 2 can't be better than step 1 allows: a pitch built on a draft positioning is "partly".
4. **Recommend the next three moves.** In order: first what blocks the most (usually a missing or stale file in step 1), then what the teams ask for most (the `sales-qa` gap list, playbook gaps). For each: the skill, the input it needs, who should be involved.
5. **If no knowledge core exists:** recommend `foundation-check` when leadership needs a diagnosis first, otherwise `knowledge-core-setup`.

## Quality rules

- Read, don't change. The navigator never writes into `knowledge-core/`.
- Every rating has evidence: a file, a version, a date.
- At most three recommendations. More is a list nobody acts on.

## Done when

- [ ] A request is routed to one skill, or two in a stated order
- [ ] Or: every step rated with evidence, stale and missing items listed
- [ ] At most three next moves, each with skill, input and people

## Output

For routing: the answer in the conversation. For the status check: `outputs/pmm-navigator/YYYY-MM-DD-status.md`

```
## Where you stand
| Step | Rating | Evidence |
## Knowledge core files
| File | Version | Status | Last change | Open items | Stale items |
## Derived foundations
| Asset | Exists | Approved | As of |
## Everyday use and the loop (last 30 days)
## Next three moves
| # | Skill | Input needed | People |
```

## Works with

- **Builds on:** the knowledge core, all outputs, governance; also `foundation-check`, `founding-pmm-plan`.
- **Hands off to:** the skill it recommends, usually `knowledge-core-setup`, `knowledge-core-refresh`, `team-playbooks` or a builder skill; also `skill-evaluation`.

## Approval

**Level 0.** It reads and recommends; it creates no content for anyone outside the team.

---
Our own structure. The routing by "when not to use" follows the pattern of `product-on-purpose/pm-skills` (Apache-2.0).
