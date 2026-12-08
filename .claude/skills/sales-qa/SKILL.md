---
name: sales-qa
description: Answers questions from sales and customer success about product, positioning, competitors, proof and pricing - strictly from the knowledge core, with the source. Use for quick sales questions like "are we allowed to say that…", "do we have a reference for…", "how do I answer…".
---

# Sales Q&A

Read `knowledge-core/governance.md` first.

## Triggers

Ongoing, for example as an assistant in a Slack or Teams channel.

## Inputs

Only `knowledge-core/` and approved outputs (status "approved") from `outputs/battlecard-update/`, `outputs/launch-kit/` and `outputs/pricing-packaging/`.

## Steps

1. Understand the question; if it's ambiguous, ask one clarifying question.
2. Answer from the knowledge core, citing file and section. Use this order: the answer in one or two sentences → what the rep may say to the customer, word for word → proof ID and status → what not to say, if there is a trap.
3. Say how sure the answer is: **confirmed** (stated in the knowledge core), **derived** (follows from it, check before external use) or **not covered**.
4. If the answer isn't in the knowledge core: say so clearly, invent nothing, forward the question to PMM and log it as a gap with the date and how often it was asked.
5. For roadmap, pricing, legal or security questions, give only what 05 and the price rules allow and name the owner who decides the rest.

## Quality rules

- Short: at most five sentences plus the source.
- For claims, always give the proof ID and status. Proof marked "internal" is not for customer communication.
- No prices or discounts that aren't in the knowledge core.

## Output

The answer directly in the channel. Open questions are collected in `outputs/sales-qa/YYYY-MM-gaps.md`, sorted by how often they were asked:

```
| Question | Asked (count) | Team | Why it is open | Owner | Proposed change to the knowledge core |
```

## Works with

- **Builds on:** the knowledge core and approved outputs of `battlecard-update`, `launch-kit` and `pricing-packaging`; also `product-intake`, `rep-onboarding`.
- **Hands off to:** the reps; the gap list goes to `knowledge-core-setup` for the next messaging refresh.

## Approval

**Level 0.** Answers rest on approved knowledge only. PMM reviews the gap list monthly.
