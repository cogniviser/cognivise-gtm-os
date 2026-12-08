---
name: company-voice-profile
description: Builds 00-company.md, the file every other skill reads first - profile, business model and GTM motion with numbers, strategy (diagnosis, five choices, assumptions), origin and stance, values as behavior, voice and tone by context, goals, decision rights and constraints. Sources are public data, real texts and a leadership interview. Use for company profile, capturing strategy, brand voice, tone of voice, style guide, or as the first step of building the knowledge core.
---

# Company profile, strategy and voice

**Step 1 · Build the knowledge core**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

`00-company.md` is the file every skill reads first. If it is shallow, every output becomes generic. So it draws on three sources, each with a clear job:

| Part of the template | Source | Never |
|---|---|---|
| 1 Profile, 2 Business model, 10 Systems | public sources, CRM, finance | estimate without labeling it |
| 3 Strategy, 4 Origin and stance, 7 Goals, 8 Decisions | interview with leadership | infer from the website |
| 6 Voice and tone | real texts that worked | adjectives from a meeting |

Read `knowledge-core/governance.md` first.

## Triggers

- First step of building the knowledge core (`knowledge-core-setup`)
- A new strategy, a rebrand, new leadership or a funding round
- Outputs sound generic or off-brand

## Not for

- Positioning and messaging → `positioning-workshop`
- The voice of one founder or expert → `thought-leadership` (voice card)

## Inputs

- Website (home, product, pricing, about, careers, blog), pitch, sales and investor decks, job ads
- CRM metrics (cycle, win rate, ACV, sources), revenue bands, retention metrics
- Texts that demonstrably worked; texts written by the founders; 2–3 good sales calls
- The narrative inventory from `knowledge-core-setup`
- 60–90 minutes with leadership (guide: [references/strategy-interview.md](references/strategy-interview.md))

## Steps

1. **Collect the facts** (parts 1, 2, 9, 10). Every entry gets a source and a confidence level E/I/A. Name the category the way customers would search for it. Describe the GTM motion with numbers: channel and pipeline-source shares, ACV and cycle by segment, the land-and-expand pattern.
   Note every market fact you come across (category words, shifts, buying behavior, dates) with its source. `market-landscape` builds `07-market.md` from it.
2. **Prepare the leadership interview.** Summarize facts, narrative inventory and contradictions beforehand, so the conversation is about choices, not data.
3. **Capture the strategy** (part 3):
   - Kernel: diagnosis → guiding policy → coherent actions
   - Five choices: how we measure winning, where we play (and deliberately don't), how we win, which capabilities, which management systems
   - "What would have to be true?": 3–5 assumptions, each with a way to test it
   - Check for bad strategy: goals instead of choices, fluff, nothing given up. Then ask again.
4. **Origin and stance** (part 4): the founding story with the default the company set out to beat; values only as observable behavior with an everyday example; what the company doesn't do, even if it brings revenue.
5. **Voice and tone from real texts** (part 6):
   - Set the output language and spelling, and the language per audience.
   - **Choose the samples carefully.** Use recent texts by the people whose voice it should be. Leave out agency texts and old material from before a repositioning. If it's unclear whether a distinct voice exists, compare samples blind.
   - No archive of good texts? Interview instead: show two to four short options for each abstract question ("which of these sounds like you?") and capture what they would never say.
   - 3–5 traits as "We are / What that means / We are not", each with an original sentence as evidence.
   - **Every trait needs a rule someone can follow without asking:** "contractions yes; never open with a question" rather than "approachable".
   - Tone per context (website, sales external and internal, support, competitive comparison, analysts, LinkedIn).
   - One before/after example, a word list with reasons, language rules.
   - Adopt the writing rules in [references/zinsser.md](references/zinsser.md) and adapt them to the voice.
   - **Voice scorecard:** five to seven checks derived from the rules, each scored yes or no, with a publish threshold (for example, at least 6 of 7). `messaging-check` uses it.
   - Confidence per section: high with three or more source texts, otherwise mark it.
   - If successful texts keep breaking the profile in the same way, the profile is probably wrong. Raise it as an open question.
6. **Goals and decision rights** (parts 7, 8): only from leadership, with baseline, owner and data source. Who decides on positioning, pricing, roadmap, budget and analysts. An owner for each knowledge core file.
7. **Gaps and contradictions** go into part 11, with owner and date.

## Quality rules

- No statement about strategy without a source from leadership or an approved document.
- Values without a behavioral example are deleted, not polished.
- Name contradictions between sources openly (the website is informal, the deck formal; the website says platform, sales sells a single product).
- Tensions in part 8 are hypotheses, never judgments of individual people.
- In competitive contexts: confident, fair, evidenced.
- Keep the previous version when voice rules change, so you can see what changed and why.

## Done when

- [ ] Every fact with a source and E/I/A; strategy only from leadership or approved documents
- [ ] 3–5 voice traits, each with evidence, a "we are not" and a followable rule
- [ ] Tone for at least three contexts; "never say" list; voice scorecard with threshold
- [ ] Goals with baseline, owner and data source; decision rights per file
- [ ] Gaps and contradictions with owner and date

## Output

Draft in `outputs/knowledge-core-setup/YYYY-MM-DD-00-company.md` following the template (parts 1–11), the collected market facts for `market-landscape`, interview notes (internal) and a list of open questions.

## Works with

- **Builds on:** the narrative inventory from `knowledge-core-setup`.
- **Hands off to:** every skill (00 is read first); `content-writer` and `messaging-check` for voice; `strategic-narrative` for strategy and stance; 07 for the story, pitch and campaign skills; also `market-landscape`, `narrative-design`.

## Approval

**Level 3:** leadership and the PMM lead. Run the Compass first (quick check with `messaging-check`). After approval, move it to `knowledge-core/00-company.md` as version 1.0.

---
Inspired by: William Zinsser, "On Writing Well" (writing rules); Lafley and Martin's "Strategic Choice Cascade" ("Playing to Win"); Richard Rumelt's kernel of diagnosis, guiding policy and coherent actions ("Good Strategy Bad Strategy") and the skill `good-strategy-bad-strategy` (wondelai/skills, MIT); `brand-voice` and `guideline-generation` (anthropics/knowledge-work-plugins, Apache-2.0) for "we are / we are not" and voice vs. tone; `product-marketing` and its `brand-voice` reference (coreyhaines31/marketingskills, MIT) for a profile built from evidence and before/after; `gtm-context` (LeadMagic/gtm-skills, MIT) for GTM motion and metrics; `tone-of-voice` (sidchaudhary/gtm-skills, MIT: followable rules, sample choice, a scorecard with a threshold) and `tone-of-voice-builder` (swan-gtm/gtm-skills, MIT: interview with options, the "never" list). Our own wording. Not affiliated with the people named.
