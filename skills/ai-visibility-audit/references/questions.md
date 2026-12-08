# Questions: ai-visibility-audit

## Intake

Ask once, in one message, only what the request and the files don't already say.

| Variable | Question | Options | Default if skipped |
|---|---|---|---|
| Engines | Which assistants do your buyers use? | ChatGPT, Claude, Gemini, Perplexity, Copilot | the two named in the last audit, else ChatGPT and Perplexity |
| Mode | With web search on, off, or both? | on, off, both | on |
| Languages | Which languages do buyers ask in? | | from `00` |
| Answers | Can I run the engines, or will you paste the answers? | run, paste | paste |
| Question set | Reuse the last version? | reuse, new block, new set | reuse |

## Quick questions when there is no knowledge core

1. In one sentence: what do you do, for whom? Default: `[OPEN]`; descriptions are recorded, not judged.
2. What does your product not do that buyers often assume? Default: no harm ranking for capabilities.
3. Which competitors do buyers compare you with? Default: competitors as named by the engines.
4. Which questions do buyers ask before they talk to you? Default: four generic questions per type, labelled assumed.
5. Do you publish prices? Default: any price in an answer is `[OPEN]`.

## Recording sheet for pasted answers

`question_id, engine, mode, date, language, run, mentioned, position, description, competitors, sources, quote (≤ 20 words)`
