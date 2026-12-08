---
name: content-writer
description: Writes marketing and sales content from the knowledge core in the company's own voice - web pages, landing pages, emails and sequences, one-pagers, ads and social posts - built on approved positioning, messaging and proof, then checked before it goes out. Use for "write a landing page", "draft an email", "copy for our website", a one-pager, ad copy, or any asset that should sound like us.
---

# Content writer

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Most AI copy sounds like everyone else because it is written from the prompt, not from the company. This skill writes from the knowledge core: the reader's situation from 01, the story and pillars from 02, the proof from 04, the voice from 00. The result sounds like the company and makes no claim it can't back up.

Read `knowledge-core/governance.md` first.

## Triggers

- A new or revised web page, landing page, email or nurture sequence, one-pager, ad or social post
- A campaign from `market-moment-campaign` or a launch from `launch-kit` needs its assets
- An asset failed `messaging-check` and needs a rewrite

## Not for

- Positioning or a new claim → `positioning-workshop`, `proof-harvest`
- Founder and expert posts in their own voice → `thought-leadership`
- Pitch decks and talk tracks → `sales-narrative`; customer stories → `customer-story`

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

1. **Pin down the brief.** One reader, one goal, one action. If the brief names several personas or goals, ask which one leads. Missing facts become `[OPEN: …]` with a recommendation, never guesses.
   Then say in one line what you were given, with the evidence:
   - **A · nothing or generic copy:** build from the knowledge core. You choose the angle, never the facts.
   - **B · a draft with a real voice:** keep its angle and its words ("ship" stays "ship"); fix the buried lead and vague lines. Where the author spent words shows their priorities; what they left out is a scope choice.
   - **C · a point edit:** change only what was asked, plus the minimum around it.
   If a writing sample is given, match its sentence length, punctuation and openings.
2. **Start from the reader's situation.** Which trigger brought them here? What do they want to get done, in their words? Write the first line about them, not about the company.
3. **Choose the message.** One pillar leads; at most two support it. Each claim gets a proof ID from 04. No approved proof, no claim: rephrase as an observation or leave it out.
4. **Outline before writing.** For a page: problem in the reader's words → what changes → how it works → proof → objection → next step. For an email: one idea, one ask. Adapt the outline to the asset, keep the logic. A page passes the five-second test: what is it, what's in it for me, what do I do next.
5. **Write in the company's voice.** Use the tone for this context from 00 and the terms from the glossary. Follow Zinsser (`company-voice-profile/references/zinsser.md`): one thought per sentence, verbs instead of nouns, concrete numbers, no fillers. Use customer phrases verbatim where they fit.
6. **Write unit by unit.** Split the asset into named units (headline, subhead, each section, proof lines, call to action). Draft two or three candidates for the units that decide whether people keep reading, each from a different angle. Pick one, lock it, move on.
7. **Test every line** with three questions: Can the reader picture it? Can it be proven true or false? Could a competitor write the same sentence? Keep lines that pass all three; sharpen lines that pass two; rewrite the rest from the facts or mark `[OPEN: …]`. Most lines stay plain and specific. A page gets one or two memorable moments, usually the headline and one section.
8. **Leave-it-alone test (B and C):** check every change. Is it clearly better, or just different? Revert what you can't justify.
9. **Check before handing over.** Run `messaging-check` in quick mode. For a choice between variants, `persona-message-test` can pre-select. Fix what the check flags.

## Quality rules

- About the reader, not about us: the first sentence names their situation or goal.
- Every number and claim has an approved proof ID. Proof marked "internal" never goes into external content.
- No AI clichés: no empty superlatives, no "In a world where…", no piled-up fragments, no cascades of dashes.
- Competitors are not named in marketing content unless the brief asks for a comparison page; then follow the battlecard and stay fair.
- Customer names, logos and quotes only with approval per 04.
- Calls to action say exactly what happens next ("Book a 30-minute call", not "Learn more").
- Respect the channel: subject lines under 50 characters, ad copy within platform limits, scannable pages.
- **The promise stays the same along the path.** The ad, the page it leads to and the follow-up email make the same promise in the same words.
- **Sequences:** each email has one job and its own angle; never the same proof twice. Define what success means (the action that ends the sequence), when someone leaves it (converted, replied, opted out, in another sequence, recent support case) and the wait between steps. Never pad a sequence to reach a number of emails.
- **A declined claim names its unlock:** if the brief asks for a claim without proof, write the closest supported claim and state what evidence would allow the original.

## Done when

- [ ] Type A / B / C stated; for B and C the author's angle and words kept
- [ ] One reader, one goal, one action; the first sentence is about the reader
- [ ] Every claim has a proof ID; nothing internal in external copy
- [ ] Every key line passed the three questions or is marked
- [ ] For sequences: success, exit and suppression rules, one job per email
- [ ] `messaging-check` quick mode passed; the output check from `messaging-check` (`scripts/check-output.py`) run

## Output

`outputs/content-writer/YYYY-MM-DD-<asset>.md` with the standard header:

```
## Brief
reader · goal · action · channel · pillar
## Draft
## Variants (headline, opening, CTA)
## For sequences: flow, waits, exit and suppression rules
## Claims and proof
| Claim | Proof ID | Status |
## Messaging check (quick)
## Open questions
```

## Works with

- **Builds on:** 00 (voice), 01, 02 and the core story, 04, 07; customer language from `voice-of-customer`; briefs from `launch-kit` and `market-moment-campaign`; also `abm-play`, `company-voice-profile`, `customer-story`, `persona-message-test`, `positioning-workshop`, `sales-narrative`, `strategic-narrative`, `team-playbooks`, `ai-visibility-audit`, `customer-language-bank`, `narrative-design`, `objection-library`, `partner-enablement`.
- **Hands off to:** `messaging-check` (always), `persona-message-test` (when variants compete), the approver at the level set.

## Approval

**Level 0** when the asset reuses approved content and the Compass is all yes (for example an email inside an approved campaign). **Level 1** for a new asset for one team. **Level 2** for new external pages and anything that several teams use. Go one level higher per the rules in `knowledge-core/governance.md`.

---
Inspired by the skills `copywriting` and `emails` (coreyhaines31/marketingskills, MIT: kinds of input, unit by unit, three questions, leave-it-alone test), `email-sequence` (anthropics/knowledge-work-plugins: exit and suppression rules), `landing-page` and `email-sequence` (sidchaudhary/gtm-skills, MIT: the same promise along the path), William Zinsser's "On Writing Well" and the principle "about the reader, not about us". Our own structure and wording.
