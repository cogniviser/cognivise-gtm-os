# SKILL.md template

Copy the block below, fill every `<…>`, delete the guidance lines (starting with `>`). Sections stay in this order; `scripts/lint-skills.py` checks them.

```markdown
---
name: <skill-name, equal to the folder name>
description: <What it produces, in one or two sentences, result first.> Use for <the words people type, 6–10 phrases, English and German where German users ask>.
---

# <Skill name in words>

**<Step 1 · Build the knowledge core | Step 2 · Derive the foundations | Step 3 · Use it every day | Learn · Feeding results back | Before step 1 · Diagnose | Across all steps · Orientation>**

**Never invent.** Every fact, number and quote needs a source you can name. No source: mark it `[OPEN]` or ask.

<One paragraph: what it does, for whom, why it exists. A reader knows from it whether this is the right skill.>

Read `knowledge-core/governance.md` first.

## Triggers

- <event or rhythm that starts it>
- <…>

Example requests:
- "<typical request>"
- "<request in German>"
- "<edge case>" (edge: <what makes it special>)

## Not for

- <job> → `<other-skill>`

## Inputs

> Three blocks: what it reads, the intake, what happens when knowledge is missing.

**Reads:** `<file>` (<sections>), … **May propose changes to:** `<file>` (<section>), only as "Proposed changes to the knowledge core".

**Intake** (asked once, in one message; a skipped answer becomes a stated assumption):

| Variable | Options | Default |
|---|---|---|
| <role> | <…> | <…> |

**Tools:** `~~<category>` (<what it adds>); everything also works with pasted material.

**Missing knowledge:** <which of the three governance paths applies, and the quick questions, at most five, in `references/questions.md`>.

## Steps

### Step 1 · <Name>
<What to read or decide, by which rule, with which threshold. "Read `references/method.md` now" where the detail lives.>

### Step 2 · <Name>
<…>

## Running on a schedule
> Only if it can run unattended: acts when, quiet run, what it remembers, when it stops, where the result goes. Never changes the knowledge core or sends anything.

## Quality rules
> Rules that hold throughout. Say each rule once.

## Done when
- [ ] <binary check a second reader can verify in the output>
- [ ] <…at least six>
- [ ] Output check run: `python3 <messaging-check skill folder>/scripts/check-output.py <file>`

## Output

`outputs/<skill>/YYYY-MM-DD-<topic>.md`, <word limit>. Delivery: <file | doc | chat | team chat thread>.

```
<the structure, or "see references/format.md">
```

## Works with

- **Builds on:** `<skill>`, …
- **Hands off to:** `<skill>`, …

## Approval

**Level <0–3>:** <who>. Run the Compass first (quick check with `messaging-check`).

---
Inspired by <method or source> (<license>); <…>. Our own wording.
```

## What good looks like in each part

| Part | Good | Weak |
|---|---|---|
| Description | "Creates a one-page battlecard … Use for battlecard, 'how do we win against X', Wettbewerbsvergleich" | "Helps with competitive intelligence" |
| Purpose | names the reader, the moment and the result | describes the topic |
| Example requests | real phrasings, one edge case, one German | invented marketing phrases |
| Intake | variables with defaults, asked once | open questions one by one |
| Steps | "Count deals per competitor in the last two quarters; below 5, write the quick dismiss only" | "Analyse the competitor" |
| Done when | "Every competitor fact has a source and a date within 90 days" | "The output is high quality" |
| Output | path, structure, word limit, channel | "a document" |
