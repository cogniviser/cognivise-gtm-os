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
2. Answer from the knowledge core, citing file and section.
3. If the answer isn't in the knowledge core: say so clearly, invent nothing, forward the question to PMM and log it as a gap.

## Quality rules

- Short: at most five sentences plus the source.
- For claims, always give the proof ID and status. Proof marked "internal" is not for customer communication.
- No prices or discounts that aren't in the knowledge core.

## Output

The answer directly in the channel; open questions collected in `outputs/sales-qa/YYYY-MM-gaps.md` for the next messaging refresh.

## Approval

**Level 0.** Answers rest on approved knowledge only. PMM reviews the gap list monthly.
