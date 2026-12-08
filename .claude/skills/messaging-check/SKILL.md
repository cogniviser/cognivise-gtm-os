---
name: messaging-check
description: Reviews texts and assets (website, deck, email, post, campaign, white paper) against the GTM Compass, positioning, core story, proof and glossary, and sets the approval level - as a two-minute quick check for teams or a full review. Use when an asset needs a review, an approval or a consistency check against the messaging, or for "can I send this out like this".
---

# Messaging check

Read `knowledge-core/governance.md` first.

## Triggers

Every new or revised asset, before it is published or handed to sales.

## Two modes

- **Quick check (default for teams):** step 0 only, result in five lines. If everything is "yes" and the level is 0, the author may approve it.
- **Full review:** steps 0–6, for levels 2 and 3, or when the quick check returns a "no".

## Inputs

- The asset (text, file or URL)
- `knowledge-core/02-positioning-messaging.md` (pillars, allowed claims, glossary)
- `knowledge-core/04-proof-library.md` (proof status)
- `knowledge-core/01-icp-personas.md` (the asset's target persona)
- `knowledge-core/00-company.md` (voice, banned words)

## Steps

0. **Compass and level.**
   - Does it fit us? (00: voice, word list)
   - Does it support the story? (02: core story, pillars; no new claim)
   - Does it serve a GTM goal? (00: which goal)
   - Is every number and claim backed by an approved proof ID?
   - Set the level per `knowledge-core/governance.md`, including the "one level higher" rules.
1. Identify the target persona and the purpose of the asset.
2. Map every key statement to a messaging pillar. Flag statements without a pillar.
3. Check every claim against the proof library: approved, internal, missing.
4. Check glossary and voice (banned words, wrong terms, form of address) and do a **Zinsser pass**: flag sentences over 20 words, noun stacks, passive voice, fillers and dash interruptions, and suggest shorter versions. Flag the opposite too: piled-up fragments and antitheses ("Not X. But Y.") that sound constructed (`company-voice-profile/references/zinsser.md`). Check that the text speaks about the reader's situation, not about "the market" in general.
5. Check the fit with the persona: does the asset address their goals and concerns?
6. Propose concrete changes: original sentence → suggestion → reason. Mark each change as **must** (an unapproved claim, a legal or competitor risk, a wrong fact), **should** (off-message, wrong term, unclear) or **could** (style). An asset can go out once all "must" changes are made.

## Quality rules

- Review, don't rewrite. Suggest only the changes that are needed.
- Every note points to the place in the asset and the rule in the knowledge core.

## Output

`outputs/messaging-check/YYYY-MM-DD-<asset>.md`

```
Result: [approval recommended / approval after changes / revision needed]
Compass: fits us [yes/no] · story [yes/no] · goal [yes/no: which] · proof [yes/no]
Approval level: [0–3], reason

## Pillar coverage
| Pillar | Covered? | Where |
## Claims
| Claim | Proof ID | Status |
## Proposed changes
| Severity (must / should / could) | Original | Suggestion | Reason |
```

## Works with

- **Builds on:** any asset, often from `content-writer`, `launch-kit`, `sales-narrative` or `market-moment-campaign`; also `abm-play`, `company-voice-profile`, `positioning-workshop`, `thought-leadership`, `voice-of-customer`.
- **Hands off to:** the approver at the level it sets; `persona-message-test` when variants need a pre-test; proposed changes back to 02 and 04.

## Approval

By the level determined: level 0 the author, level 1 the team lead, from level 2 the PMM lead.
