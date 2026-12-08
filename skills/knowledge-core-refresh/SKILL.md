---
name: knowledge-core-refresh
description: Keeps the knowledge core current - collects the "Proposed changes to the knowledge core" from all outputs, checks freshness (facts older than 90 days, prices older than 30, expired proof), resolves conflicting proposals, and prepares one versioned change set with a changelog for approval. Use monthly or quarterly, for a messaging refresh, "is our knowledge core up to date", "what has changed", or before a big launch or analyst briefing.
---

# Knowledge core refresh

**Learn · Feeding results back**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Every skill ends with proposed changes. Without someone collecting them, they stay in the outputs and the knowledge core goes stale. This skill closes the loop: from what teams learned back into the shared knowledge.

Read `knowledge-core/governance.md` first.

## Triggers

- Monthly: the light check (freshness, expiring proof, new proposals)
- Quarterly: the messaging refresh with a new version of the knowledge core
- Before a tier 1 launch, an analyst briefing or a pricing change

## Not for

- Building the knowledge core for the first time → `knowledge-core-setup`
- New research → the builder skills (`customer-research`, `competitor-profile` and others)
- Rewriting positioning → `positioning-workshop`, when the refresh shows the foundation no longer holds

## Inputs

- All files in `knowledge-core/` with their version numbers and changelogs
- Every output since the last refresh with a section "Proposed changes to the knowledge core", especially from `win-loss-analysis`, `voice-of-customer`, `competitive-radar`, `sales-qa` (gap list), `launch-kit` (reviews), `adoption-expansion`
- The playbook gaps from `team-playbooks`; open questions in `knowledge-core/gaps.md`

## Steps

1. **Collect the proposals.** Search `outputs/` for "Proposed changes to the knowledge core" since the last refresh date. One row per proposal: target file and section, the change, the source output, its evidence, the date.
2. **Check freshness.** In every file: volatile facts (prices, competitor claims, people in roles, analyst coverage, market figures) older than 90 days, prices older than 30, proof past its expiry date in 04, roadmap items in 05 that shipped or were dropped. Mark each as still valid (checked, with date), update needed, or remove.
3. **Sort and weigh.**
   - **Duplicate:** several outputs propose the same thing. Merge, and count it as stronger evidence.
   - **Conflict:** proposals contradict each other or the current core. Set them side by side with their evidence; revealed behavior outweighs stated reasons, more cases outweigh one vivid case.
   - **Thin:** a single source or fewer than five cases. Keep as a hypothesis in the file's open questions, not as a fact.
   - **Structural:** a change that touches positioning, the core story or pricing. Don't patch it; hand it to `positioning-workshop`, `strategic-narrative` or `pricing-packaging`.
4. **Check the knock-on effects.** Which approved outputs depend on a changed fact (battlecards, pitch, playbooks, website copy)? List them with their owner, so they are updated too.
5. **Prepare one change set.** Per file: the new text, the reason, the evidence, the new version number (minor for additions and corrections, major for positioning or story changes) and the changelog entry. Ideally as one pull request.
6. **Rate the health of each file.** Per file: share of entries with a source, share within its freshness limit, open `[OPEN]` items, open questions in `gaps.md`, contradictions with other files, approval status and version. Rate healthy / needs attention / unreliable, and say which skills are affected when a file is unreliable.
7. **Work through `gaps.md`.** Answer what can now be answered, drop what no longer matters, keep the rest with an owner.
8. **Report the state of the loop.** How many proposals came in, from which skills, how many were adopted, how long they waited. A skill that never proposes anything, or a team whose questions never return, is a finding.

## Running on a schedule

The monthly check can run unattended (a scheduled task). Then:
- **Acts when** at least one fact is past its limit, proof has expired, or new proposals or gaps exist. Otherwise it writes one line: "No changes needed", with the date.
- **Remembers** the date of the last run and what it reported, so it doesn't repeat itself.
- **Never changes `knowledge-core/`.** It writes the report and proposals; a person approves.
- **Stops** and reports when a file can't be read.

## Quality rules

- Never write into `knowledge-core/` before the approval at the right level.
- Every adopted change keeps its source; the changelog says why it changed.
- Expired proof is marked, not deleted.
- Rejected proposals are recorded with the reason, so they don't come back unexamined.

## Done when

- [ ] All proposals since the last refresh collected, each with source and evidence
- [ ] Freshness checked in every file; expired proof and outdated prices marked
- [ ] Duplicates merged, conflicts set out with evidence, thin evidence kept as hypotheses, structural changes handed on
- [ ] Knock-on list of dependent outputs with owners
- [ ] Health rated per file; `gaps.md` worked through
- [ ] One change set with versions and changelog entries, ready for approval

## Output

`outputs/knowledge-core-refresh/YYYY-MM-DD-refresh.md`

```
## Summary: proposals in, adopted, held, rejected; files affected
## Health per file
| File | Version | Sourced | Fresh | Open items | Contradictions | Rating |
## Freshness
| File | Item | As of | Status (valid / update / remove) |
## Proposals
| File · section | Change | Source output | Evidence | Decision | Reason |
## Conflicts and how they were weighed
## Handed on (structural changes)
## Knock-on: outputs to update
| Output | Owner | What changes |
## Change set (new versions and changelog entries)
## State of the loop
```

## Works with

- **Builds on:** `win-loss-analysis`, `voice-of-customer`, `competitive-radar`, `sales-qa`, `launch-kit`, `adoption-expansion`, `team-playbooks` and every other output with proposed changes; also `knowledge-core-setup`, `pmm-navigator`, `ai-visibility-audit`, `analyst-briefing`, `pmm-impact-review`, `skill-evaluation`.
- **Hands off to:** the approvers per governance; `positioning-workshop`, `strategic-narrative` and `pricing-packaging` (structural changes); `team-playbooks`, `battlecard-update` and `sales-narrative` (knock-on updates).

## Approval

**Level 3** for the change set, because it changes the knowledge core. The monthly freshness check alone is level 2. Run the Compass first (quick check with `messaging-check`).

---
Inspired by the versioning and changelog practice in `product-marketing` (coreyhaines31/marketingskills, MIT), the dated claim ledger in `gtm-context-bootstrap` (LeadMagic/gtm-skills) and the freshness check in `context-engine` (alirezarezvani/claude-skills, MIT). Our own structure and wording.
