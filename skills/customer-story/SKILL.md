---
name: customer-story
description: Creates an evidenced customer story or case study for B2B software - interview guide, before and after, approved numbers, and versions for website, sales, story bank, LinkedIn and analysts. Use for a case study, reference story, success story or customer reference.
---

# Customer story

**Step 2 · Derive the foundations**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

A good customer story tells how a company left the comfortable default behind, with the customer as the hero and the vendor as the guide. Once approved, it is the strongest proof in the knowledge core.

Read `knowledge-core/governance.md` first.

## Triggers

- A customer with a measurable result who is willing to be a reference (per CS or `proof-harvest`)
- A gap in the story bank or the analyst reference program
- A new segment without a reference

## Not for

- Short anonymous stories for sales calls → `story-bank`
- A single quote or metric → `proof-harvest`

## Inputs

- The proof entry in `04-proof-library.md` (status at least "requested")
- CRM data on the deal, CS notes, usage data (if approved)
- An interview with the customer (30–45 minutes), the core story and 02

## Steps

1. **Check suitability.** Does the customer fit the ICP? Is there a number? Is approval realistic? If not, plan an anonymous story for the story bank. Plan **a series, not one trophy:** which segments, problems and personas are not yet covered by any story? Choose the next customer to fill that gap.
2. **Prepare the interview.** Four blocks:
   - Before: How did it work? What was the default? What did it cost?
   - Trigger: What started the search? Which alternatives were considered?
   - Decision: Why this choice? What concerns were there?
   - After: What's different? Which number proves it? What would you advise others?
3. **Run or analyze the interview.** Mark verbatim quotes; note numbers with source and period.
4. **Build the story.** Lead with the result, then: hero (customer, role) → default → trigger → choice → the way there (including obstacles) → result → outlook. Name obstacles honestly; it builds credibility. The target reader must recognize their own situation in the first 100 words. Use at most two anchor numbers, each verified. Add a second voice where possible: a quote from another role (IT, finance) makes it credible to the buying group.
5. **Derive the versions:**
   - Website: 400–600 words, a quote, three numbers
   - Sales: one page, situation / solution / result, matching persona
   - Story bank: a 60-second version in bullets
   - LinkedIn: a short post from the customer's point of view, approved by the customer
   - Analysts: a reference profile for `analyst-radar`
6. **Anonymous version, if needed:** remove what identifies the customer (name, city, unusual numbers, unique product), keep what makes it real (industry, size range, the problem in their words, the obstacle). Then check: could a competitor or a colleague in the industry still recognise the customer? If yes, generalize further.
7. **Get approval.** Text, quotes, numbers, logo: in writing, with a date. Update the status in 04.
8. **Ask about the reference program.** Would the customer also take prospect calls, analyst calls or press? Record what they agree to, for how long, in the reference program in 04.

## Quality rules

- Quotes verbatim, short, approved by the customer.
- Numbers with period and measurement method; no extrapolation without labeling it.
- Don't disparage the previous vendor.
- Personal names only with consent; otherwise the role.
- A story without a number is a testimonial. Label it as such.
- Never imply a cause the delivery team won't stand behind ("thanks to X, revenue grew 40%" when much else changed).
- Use stories where buyers are moving: proposal appendix, follow-up after the demo, the relevant landing page.

## Done when

- [ ] The gap in the series this story fills is named
- [ ] Result first; reader recognition in the first 100 words
- [ ] At most two anchor numbers, each with period and method, approved
- [ ] Anonymous version passed the recognition check
- [ ] Written approval and the reference-program consent recorded in 04

## Output

`outputs/customer-story/YYYY-MM-DD-<customer-or-industry>.md` with all versions, interview notes (internal), approval status and "Proposed changes to the knowledge core" (new or updated proof in 04).

## Works with

- **Builds on:** `proof-harvest` (candidates and status), `adoption-expansion` (value reviews), CS; also `partner-enablement`.
- **Hands off to:** 04 (proof and the reference program), `story-bank`, `content-writer` (website version), `analyst-radar` (reference profiles); also `proof-harvest`.

## Approval

**Level 3:** the customer (in writing), the CS owner and the PMM lead. Run the Compass first (quick check with `messaging-check`).

---
Inspired by the skill `customer-research` and the case-study sections in `sales-enablement` (coreyhaines31/marketingskills, MIT), `b2b-case-study-production` (swan-gtm/gtm-skills, MIT: recognition in the first 100 words, anonymize without bleaching, a series not a trophy), `case-study-builder` (LeadMagic/gtm-skills: result first, a second voice), and the principle of the customer as the hero. Our own wording.
