---
name: thought-leadership
description: Develops a point of view and LinkedIn content for founders, executives and experts at a B2B software company - topic pillars, hooks, posts, carousels and an editorial plan built from the core story and real customer signals, without AI clichés. Use for thought leadership, LinkedIn posts, executive branding, a point of view, a content plan or ghostwriting.
---

# Thought leadership

**Step 3 · Use it every day**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

Thought leadership means a reasoned opinion on a problem the audience has, one you can defend when someone disagrees. The core story supplies the stance, customer signals supply the proof, the person supplies their own experience.

Read `knowledge-core/governance.md` first.

## Triggers

- A founder or executive should become more visible
- A campaign needs voices (`market-moment-campaign`)
- The monthly editorial plan
- A launch needs a second wave (`launch-kit`)

## Not for

- Company channels and campaign assets → `content-writer`, `market-moment-campaign`
- Press work and journalist pitches → `market-moment-campaign` (earned media)

## Inputs

- The core story, `00-company.md` (voice), `01-icp-personas.md`, `07-market.md` (shifts and moments)
- Insights from `voice-of-customer`, `win-loss-analysis`, `competitive-radar`
- The person's own texts (for voice and style), if available
- **The voice card** for this person: their real words, the arguments they own, what they would never say, two or three of their best posts. Build it from their own posts and talks, not from a description. Keep it in `outputs/thought-leadership/<person>-voice-card.md` and update it whenever they correct a draft.
- **The post log:** every published post with date, hook, core argument, attachment and response.

## Steps

0. **Read the history first.** Read the post log and the last ten posts. What was argued already? What started conversations?
1. **Sharpen the point of view.** Three theses that part of the audience would disagree with. Per thesis: the default it questions, the proof, the person's own experience.
2. **Topic pillars.** 3–4 pillars, e.g. thesis, customer observation, behind the scenes, market moment. Set the mix.
3. **Find the angles in fresh signals:** this week's news, a customer conversation, a radar signal, a market moment from 07. Check the date of every news item. Does this person plausibly follow this source, and does their audience care?
4. **Repeat check.** Compare each angle with the post log and the "never say" list. Drop or re-angle anything that repeats a recent argument.
5. **Interview for specifics** before writing: the number, the mistake, the moment, the customer situation. Without them, the post is generic.
6. **Hooks.** Three variants per post: observation, contradiction, scene. No clickbait. A post that takes a position or asks a real question invites replies; a neutral summary gets scrolled past.
7. **Write the posts.** One idea per post. Scene or observation → context → consequence → a question for readers. Short sentences, concrete numbers with sources. Links go in the first comment.
8. **Mix formats.** Text, carousel (5–8 slides), a short video script, a comment on an industry post.
9. **Editorial plan.** Four weeks, 2–3 posts per week, mapped to pillar and persona, published when the audience reads. The person answers comments individually in the first hour; that matters more than the post itself. Plan a second wave for important posts: how it was made, what went wrong, or the method a few days later. Paid reach only behind posts that already did clearly better than the person's usual response.
10. **Learn.** After four weeks: which topics started conversations with ICP accounts, not just likes?

## Quality rules

- **No AI clichés:** no empty superlatives, no cascades of dashes, no "In a world where…", no emoji lists without substance.
- No post without the person's own observation or proof.
- Customer quotes only when approved, without personal names.
- Product promotion in at most one post in five, and clearly as such.
- The person must be able to stand behind every post. Ghostwriting only with their approval.
- Never invent a number, a client, a result or a quote, not even as a placeholder.
- Never edit a post after it goes live, and never post and leave.

## Done when

- [ ] Voice card exists and was read; post log checked; no repeat of a recent argument
- [ ] Each post has the person's own observation or approved proof
- [ ] Every news peg dated; link in the first comment
- [ ] Plan includes comment time and, for key posts, a second wave

## Output

`outputs/thought-leadership/YYYY-MM-DD-<person>.md`: point of view, pillars, editorial plan, drafts with hook variants, measurement plan.

## Works with

- **Builds on:** `strategic-narrative`, 07, `voice-of-customer`, `win-loss-analysis` and `competitive-radar`; also `market-moment-campaign`, `story-bank`, `launch-kit`, `market-landscape`, `customer-language-bank`, `narrative-design`.
- **Hands off to:** `market-moment-campaign` (voices for a campaign), `messaging-check`.

## Approval

**Level 0 when a post passes the Compass and uses approved proof only; the person approves it. Otherwise level 2. Point of view and pillars: level 2.** Run the Compass first (quick check with `messaging-check`). The person and the PMM lead.

---
Inspired by the skill `social` (coreyhaines31/marketingskills, MIT; hook formulas, "no AI tells") and `social-content-engine` (anthropics/knowledge-work-plugins, Apache-2.0), `linkedin-ghostwriting` and `launch-window-mechanics` (swan-gtm/gtm-skills, MIT: voice card, post log, repeat check, the first hour) and `linkedin-content` (alirezarezvani/claude-skills, MIT: interview for specifics). Our own wording.
