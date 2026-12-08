---
name: content-writer
description: Writes marketing and sales content from the knowledge core in the company's own voice - web pages, landing pages, emails and sequences, one-pagers, ads and social posts - built on approved positioning, messaging and proof, then checked before it goes out. Use for "write a landing page", "draft an email", "copy for our website", a one-pager, ad copy, or any asset that should sound like us.
---

# Content writer

Most AI copy sounds like everyone else because it is written from the prompt, not from the company. This skill writes from the knowledge core: the reader's situation from 01, the story and pillars from 02, the proof from 04, the voice from 00. The result sounds like the company and makes no claim it can't back up.

Read `knowledge-core/governance.md` first.

## Triggers

- A new or revised web page, landing page, email or nurture sequence, one-pager, ad or social post
- A campaign from `market-moment-campaign` or a launch from `launch-kit` needs its assets
- An asset failed `messaging-check` and needs a rewrite

## Inputs

- The brief: asset type, goal (the one action the reader should take), audience, channel, length, deadline
- `00-company.md` (voice and tone per context, word list, form of address, output language)
- `01-icp-personas.md` (the persona's situation, triggers, objections, their words)
- `02-positioning-messaging.md` (core message, pillars, allowed claims, glossary) and the core story
- `04-proof-library.md` (approved proof only), `07-market.md` (shifts and moments, if the asset uses one)
- Customer language from `voice-of-customer` or `customer-research`
- The current version of the asset, if it exists
- `07-market.md`, section "Regional buying specifics", for language, form of address and references per region

## Steps

1. **Pin down the brief.** One reader, one goal, one action. If the brief names several personas or goals, ask which one leads. Missing facts become `[OPEN: …]`, never guesses.
2. **Start from the reader's situation.** Which trigger brought them here? What do they want to get done, in their words? Write the first line about them, not about the company.
3. **Choose the message.** One pillar leads; at most two support it. Each claim gets a proof ID from 04. No approved proof, no claim: rephrase as an observation or leave it out.
4. **Outline before writing.** For a page: problem in the reader's words → what changes → how it works → proof → objection → next step. For an email: one idea, one ask. Adapt the outline to the asset, keep the logic.
5. **Write in the company's voice.** Use the tone for this context from 00 and the terms from the glossary. Follow Zinsser (`company-voice-profile/references/zinsser.md`): one thought per sentence, verbs instead of nouns, concrete numbers, no fillers. Use customer phrases verbatim where they fit.
6. **Write two or three variants** of the parts that decide whether people keep reading: headline, subject line, opening, call to action. Each variant takes a different angle, not just different words.
7. **Check before handing over.** Run `messaging-check` in quick mode. For a choice between variants, `persona-message-test` can pre-select. Fix what the check flags.

## Quality rules

- About the reader, not about us: the first sentence names their situation or goal.
- Every number and claim has an approved proof ID. Proof marked "internal" never goes into external content.
- No AI clichés: no empty superlatives, no "In a world where…", no piled-up fragments, no cascades of dashes.
- Competitors are not named in marketing content unless the brief asks for a comparison page; then follow the battlecard and stay fair.
- Customer names, logos and quotes only with approval per 04.
- Calls to action say exactly what happens next ("Book a 30-minute call", not "Learn more").
- Respect the channel: subject lines under 50 characters, ad copy within platform limits, scannable pages.

## Output

`outputs/content-writer/YYYY-MM-DD-<asset>.md` with the standard header:

```
## Brief
reader · goal · action · channel · pillar
## Draft
## Variants (headline, opening, CTA)
## Claims and proof
| Claim | Proof ID | Status |
## Messaging check (quick)
## Open questions
```

## Works with

- **Builds on:** 00 (voice), 01, 02 and the core story, 04, 07; customer language from `voice-of-customer`; briefs from `launch-kit` and `market-moment-campaign`; also `abm-play`, `company-voice-profile`, `customer-story`, `persona-message-test`, `positioning-workshop`, `sales-narrative`, `strategic-narrative`.
- **Hands off to:** `messaging-check` (always), `persona-message-test` (when variants compete), the approver at the level set.

## Approval

**Level 0** when the asset reuses approved content and the Compass is all yes (for example an email inside an approved campaign). **Level 1** for a new asset for one team. **Level 2** for new external pages and anything that several teams use. Go one level higher per the rules in `knowledge-core/governance.md`.

---
Inspired by the skills `copywriting` and `emails` (coreyhaines31/marketingskills, MIT), William Zinsser's "On Writing Well" and the principle "about the reader, not about us". Our own structure and wording.
