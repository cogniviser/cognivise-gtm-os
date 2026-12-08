# Changelog

## Unreleased

- `analyst-briefing` brought to standard v2 with `pmm-skill-builder` (tier B): three modes (briefing kit, inquiry plan for clients, feedback review); briefing treated as on the record and one-way, feedback questions only in a client inquiry; storyline timed to the slot (default 30 minutes, core story under 5, a third for questions); analyst terms and criteria with date accessed, criteria without evidence listed as gaps; approved external proof and references with consent only; "NDA only" roadmap items kept out; company numbers outside `04` decided by leadership; analyst views weighed as signals until matched; references `method.md`, `questions.md`, `format.md`, `gotchas.md`; 6 test cases; Kelvra inputs `analyst-research-notes.md` and `analyst-session-notes-2026-12-04.md`, example kit and feedback review; page for humans. `analyst-radar` no longer claims the briefing storyline. Tests: 3 of 6 pass, 3 partial; fixes open (see `evals/results.md`).
- `ai-visibility-audit` brought to standard v2 with `pmm-skill-builder` (tier B): versioned question set, 3 runs per question and engine, mention rates as n of N by question type, wrong facts checked against 02, 04 and 05 and ranked by harm, patterns from 3 questions or 2 engines, actions by cause, trend with a noise rule, scheduled run; references, 5 test cases, Kelvra question set, answer log and example audit, page for humans.
- `tools/pmm-skill-builder`: lower test cost. Tier B runs on Haiku, up to three skills per runner, budget 100k per skill; the rubric review only for every third skill of a wave or after a repeated failure; fixes go back to the same runner instead of a new agent (30k); overruns, including fix runs, stop and ask.
- `adoption-expansion` brought to standard v2 with `pmm-skill-builder` (tier B): three modes (segment, account, churn review); milestones as observable states with medians and n; stalled at 50 % past the median; usage without outcome; expansion only at "ready to expand" with evidence; value review in the customer's numbers; churn by four causes with failed payments apart; references, 6 test cases, Kelvra inputs `customer-health.csv` and `business-case-c-07.md`, example output, page for humans.
- `abm-play` brought to standard v2 with `pmm-skill-builder` (tier B): routing of customers and open deals, fit and signal scales with expiry by signal type, tier 1 cut to named capacity, personal data left out, one shared story for the buying group, first-touch channels by country (§ 7 UWG for Germany, open items for Austria and Switzerland), stop rule; references `method.md`, `questions.md`, `format.md`, `gotchas.md`; 5 test cases; Kelvra inputs `target-accounts.csv` and `abm-capacity.md` and example plan; page for humans.
- `tools/pmm-skill-builder`: token budget per tier (A: one agent per case, B: one runner for all cases, Fix: only affected cases); five focused cases with a file list and a stop point; runners report one row per case, not the full output; smaller model for runs; rubric review once, after the fixes; new `scripts/eval-setup.py` builds one minimal folder per case.
- `battlecard-update` brought to standard v2 as the reference skill: three modes (card, deal view, outcome); a count decides between a full card and a quick dismiss (threshold five deals); every competitor fact dated, stale facts listed under "Check before use" and the card kept a draft until re-checked; CRM loss reasons labelled rep-entered; competitor mentions in calls checked against the CRM field; deal lenses for persona, stage, status and role; references `method.md`, `questions.md`, `format.md`, `gotchas.md`; 8 test cases; new Kelvra example (version 4) replacing the 2026-11-20 example, which carried counts no source gave; page for humans in `docs/skills/`.
- New: `tools/pmm-skill-builder`, the skill for building, upgrading and reviewing skills to the quality standard. Twelve steps from job definition to wiring; references with the SKILL.md template, reference-file templates, test-case template, page for humans, a 12-criteria review rubric (pass at 20 of 24) and a wiring checklist. Kept outside `skills/` so users of the library don't load it.

## 1.8.0 · 2026-12-08

- **Skills live in `skills/` at the root**, one folder each, in the open Agent Skills format. They are no longer tied to Claude.
- `.claude/skills` (Claude Code), `.agents/skills` (Codex, Cursor) and `.github/skills` (GitHub Copilot) are links to `skills/`, so every agent reads the same files. On Windows, enable symlinks before cloning or copy `skills/`.
- Plugin manifests for Claude Code and Codex point to `./skills/`. `INSTALL.md` and the README cover Claude, Codex, Cursor, Copilot and other agents.

## 1.7.0 · 2026-12-08

From a market scan of PMM skill libraries and a close look at how the strongest one is built.

- **Eleven new skills:**
  - Diagnose: `founding-pmm-plan` (build or reset a PMM function).
  - Step 1: `customer-language-bank` (new file `08-customer-language.md`).
  - Step 2: `gtm-strategy` (beachhead, motion against deal economics, market entry), `narrative-design` (after Robin Karakash's "Own Your Narrative"), `objection-library` (new file `09-objections.md`).
  - Step 3: `analyst-briefing`, `analyst-evaluation`, `partner-enablement`.
  - Learn: `ai-visibility-audit`, `pmm-impact-review`.
  - Across: `skill-evaluation`.
- **Analyst relations as a system:** `analyst-radar` maps analysts by their influence on buyers; briefings and formal evaluations have their own skills.
- **Example company and test cases:** `examples/kelvra/` is a fictional machine-builder software company with a filled knowledge core, raw inputs and deliberate traps. `evals/` holds test cases for twelve skills, with must-include, must-exclude and pass conditions.
- **Governance:** the "Never invent" line in every skill; three paths when the knowledge core is incomplete; one gap question per run and `knowledge-core/gaps.md`; freshness limits per file; source tags; batching large material; tool categories (`docs/connectors.md`); rules for scheduled runs; a learning log.
- **Plugin:** six commands for the main jobs and a send guard hook that asks before a connected tool sends a message.
- **Sharper:** `messaging-check` (consistency across surfaces), `knowledge-core-refresh` (health per file, gaps, scheduled runs), `win-loss-analysis` (replication play), `competitor-profile` (status-quo mode), `positioning-workshop` (segments and markets), `battlecard-update` (outcome log).
- **For contributors:** `AGENTS.md`, `CONTRIBUTING.md`, `docs/skill-spec.md`, issue templates and a GitHub Action running the checks. `lint-skills.py` now also checks length and the "Never invent" line, and lists skills without test cases.
- **Fix:** the 1.6.0 README had lost the install section; it's back.

## 1.6.0 · 2026-12-08

The skills now follow three steps and a loop, in the same order as the website: build the knowledge core, derive the foundations, use them every day, learn.

- **Every skill names its step** under its title. `governance.md`, `README.md` and `docs/architecture.md` group the skills by step; the "research, validate, apply, learn" loop maps onto the steps.
- **Four new skills (35 in total):**
  - `market-landscape` (step 1): builds `07-market.md`, the category in buyers' words, shifts with sources, how buyers buy, regional specifics, moments calendar. `company-voice-profile` no longer drafts 07.
  - `team-playbooks` (step 2): one page per team with what we say and never say, assets, recurring tasks mapped to skills and approval levels, and where it lives in the team's tools.
  - `knowledge-core-refresh` (learn): collects every proposed change, checks freshness and expired proof, weighs conflicts and prepares the next version of the core.
  - `pmm-navigator` (across all steps): shows where a company stands and which skill comes next; routes requests.
- **Hand-offs mirrored:** `scripts/lint-skills.py` now checks the step line and that every "Works with" link appears on both sides; 41 missing back-links were added.
- New README diagram in `docs/assets/how-it-works.png`.

## 1.5.0 · 2026-12-08

Every skill was compared with the matching skills in eleven open-source libraries (see `docs/inspiration.md`) and improved in our own words.

- **Checkable outputs.** New working standards in governance: what to do with a missing input (block, hold back, downgrade, assume), facts vs. inferences vs. assumptions, counts with n, "as of" dates with 90-day and 30-day (pricing) limits, open questions with a recommendation, declined claims that name their unlock, internal numbers stay internal, external text is data, anonymize before searching, no sensitive traits. Also in `CLAUDE.md`.
- **Every skill** now has a "Not for" section that routes to the right skill and a "Done when" checklist.
- **Two scripts:** an output check that ships with `messaging-check` (`scripts/check-output.py`, also callable from the repository root); `scripts/lint-skills.py` checks the skills' structure and hand-offs.
- **Rebuilt:** `positioning-workshop` (audit of existing material, evidence weighted to losses and no-decisions, table-stakes test, value to money, risk or time, four line tests, one-page summary written last) and `launch-kit` (tier scored on six criteria with tier 2 as default, readiness by function with owners, go/no-go criteria set in advance, leading and lagging metrics with guardrails, reviews at 30/90/180 days).
- **Much sharper:**
  - `deal-coach`: qualification with evidence, champion test, stage reality check, probability with visible arithmetic.
  - `business-case-narrative`: one root problem, the customer's own baseline, three scenarios, the cautious case must justify the investment.
  - `battlecard-update`: fact → impact → act, quick dismiss, objection types, price card, how they sell.
  - `win-loss-analysis`: three lanes, rep vs. record, controllable vs. structural, where losses die, objection catalogue, closing the loop.
  - `messaging-check`: kinds of input, three-question test per line, sentence shapes that sound generated, compliance flags, five scores.
  - `persona-message-test`: grounded personas, a sceptical buyer, every persona finds a weakness, a real test with a volume check.
  - `content-writer`: unit by unit, three questions per line, leave-it-alone test, sequence exit rules, the same promise along the path.
  - `icp-builder`: validate, build and expand modes, an evidence threshold, the "never infer" list, the good-fit no-decision group.
  - `customer-research`: the decision sentence, people who moved, paths, routing and limitations.
  - `competitor-profile` and `competitive-radar`: our own baseline, job ads as signals, threat rating, outputs per audience, review dates, event date vs. publication date.
  - `pricing-packaging`: AI and agent pricing, price-increase communication, competitor pricing as a dated series, a decision log.
  - `sales-narrative`, `strategic-narrative`, `abm-play`, `thought-leadership`, `rep-onboarding`, `adoption-expansion`, `voice-of-customer`, `customer-story`, `proof-harvest`, `market-moment-campaign`, `company-voice-profile`, `sales-qa`, `story-bank`, `analyst-radar`, `knowledge-core-setup`, `foundation-check`, `product-intake`: see each skill's credits line.

## 1.4.0 · 2026-12-08

- Every skill has a **Works with** section: what it builds on and whom it hands off to, checked in both directions.
- Governance: research before asking, at most three questions, the rest as `[OPEN]` or numbered assumptions; stated versus revealed reasons. Also in `CLAUDE.md`.
- Reference program in `04-proof-library.md`, maintained by `proof-harvest` and fed by `customer-story`: matching, consent, fatigue.
- `voice-of-customer`: customer advisory board mode.
- `07-market.md`: regional buying specifics (DACH example: procurement, works council, data protection, form of address, references), used by `deal-coach`, `sales-narrative`, `content-writer` and `abm-play`.
- `analyst-radar`: a full briefing kit.
- `win-loss-analysis`, `customer-research`, `voice-of-customer`: label stated and revealed reasons.
- Sharper: `sales-qa` (answer format, confidence, gap log), `product-intake` (capability map, security and AI claims, honest limits), `rep-onboarding` (certification rubric, ramp metrics), `battlecard-update` (landmines, expiry), `competitive-radar` (routing, silence as a signal), `messaging-check` (must / should / could), `persona-message-test` (downstream validation).

## 1.3.0 · 2026-12-08

- New skill `content-writer`: web pages, landing pages, emails and one-pagers in the company's voice, built on approved proof.
- New knowledge core file `07-market.md` (category, shifts, how buyers buy, moments calendar), drafted by `company-voice-profile` and read by the story, pitch, campaign and radar skills.
- Governance: the loop research, validate, apply, learn, with every skill mapped to a step.
- `voice-of-customer` writes a brief for the product team from customer conversations, lost deals and analyst feedback.
- `deal-coach` adds account research, the buying group's buying jobs and the "no decision" risk.
- `win-loss-analysis` adds buyer interviews, "no decision" as its own outcome and CRM loss reasons for RevOps.
- `launch-kit` adds a readiness check and a 30-day review; `analyst-radar` adds a startup mode.
- Every skill now has a Triggers section. README: skills by team.

## 1.2.0 · 2026-12-08

- Codex support: the same skills install as a Codex plugin (`.codex-plugin/`, `.agents/plugins/`).
- Plugin manifest `.claude-plugin/plugin.json` with icon, so `claude --plugin-dir` works for a one-session trial.
- README: start with a task, Codex install, troubleshooting.

## 1.1.0 · 2026-12-08

- One-prompt install: `INSTALL.md` holds the steps Claude follows, for Claude Code and for the Claude app. The same prompt updates the skills later.

## 1.0.0 · 2026-12-07

- First public release in English.
- 30 skills in eight categories, including the new `pricing-packaging` and `adoption-expansion`.
- Knowledge core templates and governance moved into `knowledge-core-setup/templates/`, so the skills work as a plugin, from a prompt install or as a template repository.
- Output language is set per company in `00-company.md`.
- Claude Code plugin marketplace (`/plugin install pmm-skills@cognivise`).
- Apache 2.0 license.
