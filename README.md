# Cognivise PMM AI Skills

**Give your AI a product marketing brain.**

Your AI is only as good as what it knows about your business. These open-source skills put your market, customer and product knowledge to work across your go-to-market teams: one shared understanding, applied to the work your teams do every day.

Built for B2B software companies with complex buying decisions: buying groups, procurement, analysts, references. Most AI skills start with a prompt and write copy right away. These start with your knowledge: first a versioned **knowledge core**, then the foundations derived from it, then the everyday work of your go-to-market teams. Clear **governance** keeps every output evidenced, on message and safe to use, and every skill is tested against a fictional example company.

---

## How it works

![Three steps: build the knowledge core, derive the foundations, use them every day. What teams learn flows back into the knowledge core.](docs/assets/how-it-works.png)

| Step | What happens | Result | Skills |
|---|---|---|---|
| **1 · Build the knowledge core** | Capture what you know about your market, buyers, competitors, product and proof, from CRM, calls, interviews and your website | One approved, versioned source of truth in `knowledge-core/` | `knowledge-core-setup`, `company-voice-profile`, `market-landscape`, `product-intake`, `customer-research`, `customer-language-bank`, `icp-builder`, `competitor-profile`, `proof-harvest`, `analyst-radar` |
| **2 · Derive the foundations** | Turn that knowledge into the decisions and assets every team needs | One story, approved once, used everywhere | `positioning-workshop`, `strategic-narrative`, `narrative-design`, `gtm-strategy`, `pricing-packaging`, `sales-narrative`, `battlecard-update`, `objection-library`, `story-bank`, `customer-story`, `launch-kit`, `team-playbooks` |
| **3 · Use it every day** | Teams apply it to everyday tasks, on their own and within the approved story | Everyday tasks done faster, on message, checked before they go out | `deal-coach`, `business-case-narrative`, `sales-qa`, `content-writer`, `messaging-check`, `persona-message-test`, `market-moment-campaign`, `abm-play`, `thought-leadership`, `rep-onboarding`, `partner-enablement`, `adoption-expansion`, `analyst-briefing`, `analyst-evaluation` |
| **Learn** | Won and lost deals, customer feedback and competitor moves flow back as proposed changes | A knowledge core that stays current | `win-loss-analysis`, `voice-of-customer`, `competitive-radar`, `ai-visibility-audit`, `pmm-impact-review`, `knowledge-core-refresh` |

Before step 1, `foundation-check` tells you where the gaps are and `founding-pmm-plan` settles who owns what. At any point, `pmm-navigator` shows where you stand and which skill comes next, and `skill-evaluation` tests the skills themselves.

- **Knowledge core** (`knowledge-core/`): Markdown files for the company, customers (ICP and personas), positioning and messaging, competition, proof, product and pricing, analysts, the market, customer language and objections, plus `gaps.md` for questions the skills couldn't answer. Every skill reads it first. A filled example: [`examples/kelvra/`](examples/kelvra/) (fictional).
- **Governance** (`knowledge-core/governance.md`): every claim needs approved proof, every market statement a source. The GTM Compass and four approval levels let teams move fast in step 3 while steps 1 and 2 are approved by the people who own them.
- **Skills** (`skills/`, one folder per skill, readable by any agent that supports Agent Skills): each names its step and has triggers, a "Not for" section, steps, quality rules, a "Done when" list, an output format and an approval level. Outputs are saved as drafts to `outputs/`.
- **Handoffs:** every skill ends with "Works with": what it builds on and whom it hands off to, checked in both directions by `scripts/lint-skills.py`.

## Install

### Option 1 · Ask Claude to install it (easiest)

Paste this prompt into Claude Code, or into Claude on the web or desktop:

```text
Install the Cognivise PMM AI Skills: https://github.com/cogniviser/cognivise-gtm-os/blob/main/INSTALL.md
```

Claude reads [`INSTALL.md`](INSTALL.md) and does the rest. In a project folder it copies the skills into the folder your agent reads (`.claude/skills/`, `.agents/skills/` or `.github/skills/`). In the Claude app it packages them for upload. Use the same prompt with "Update" instead of "Install" to get new versions later.

### Option 2 · Claude Code plugin

```text
/plugin marketplace add cogniviser/cognivise-gtm-os
/plugin install pmm-skills@cognivise
```

Start a new session afterwards. Claude picks the skills up automatically when a task matches. The plugin also adds commands for the main jobs (`/pmm-skills:start`, `/pmm-skills:setup-knowledge-core`, `/pmm-skills:refresh-knowledge-core`, `/pmm-skills:check-asset`, `/pmm-skills:prep-deal`, `/pmm-skills:test-skill`) and a send guard that asks before any connected tool sends a message.

**Try it for one session first.** Clone the repository and start Claude Code with the plugin loaded, without installing anything:

```sh
git clone https://github.com/cogniviser/cognivise-gtm-os.git
claude --plugin-dir ./cognivise-gtm-os
```

### Option 3 · Codex

The same skills work in OpenAI Codex. Clone the repository into a permanent folder and add it as a local marketplace:

```sh
git clone https://github.com/cogniviser/cognivise-gtm-os.git
codex plugin marketplace add "/absolute/path/to/cognivise-gtm-os"
codex plugin add pmm-skills@cognivise
```

If your Codex version has no `plugin add` command, select `cognivise` in the plugin interface, enable `pmm-skills` and start a new session. See the [OpenAI plugin documentation](https://developers.openai.com/plugins/build/plugins).

### Option 4 · Cursor, GitHub Copilot and other agents

The skills follow the open Agent Skills format (a folder with a `SKILL.md`). Copy the folders from `skills/` into the folder your agent reads: `.agents/skills/` for Cursor (and Codex), `.github/skills/` for GitHub Copilot in VS Code. Add the working rules from `CLAUDE.md` to your project's `AGENTS.md`.

### Option 5 · Use this repository as your workspace

Click **Use this template** (or fork it), clone your copy and open it in Claude Code, Codex, Cursor or VS Code with Copilot. The skills live in `skills/`; `.claude/skills`, `.agents/skills` and `.github/skills` link to it, so each agent loads them automatically and `CLAUDE.md` sets the working rules. Pull updates from this repository later with `git fetch` and `git merge`.

### Option 6 · Claude on the web or desktop

Zip each skill folder you want (the folder name must match the skill name) and upload it under **Customize → Skills → Upload a skill**. Keep your knowledge core files in a Claude Project so the skills can read them.

```bash
mkdir -p dist && cd skills && for d in */; do zip -qr "../dist/${d%/}.zip" "$d"; done
```

## Start with a task

Describe what you want to achieve. Claude picks the matching skill, or you name it directly.

| You want to | Start with |
|---|---|
| Know whether your GTM foundation holds before you scale | `foundation-check` |
| Find out where you stand and what to do next | `pmm-navigator` |
| Set up the shared knowledge every skill reads | `knowledge-core-setup` |
| Bring the approved story to every team | `team-playbooks` |
| Keep the knowledge core current | `knowledge-core-refresh` |
| Sharpen positioning and the story your teams tell | `positioning-workshop`, `strategic-narrative` |
| Prepare a deal, a pitch or a business case | `deal-coach`, `sales-narrative`, `business-case-narrative` |
| Keep up with competitors and win more often | `competitor-profile`, `battlecard-update`, `win-loss-analysis` |
| Write a landing page, an email or a one-pager | `content-writer` |
| Check copy before it goes live | `messaging-check` |
| Bring the market into product decisions | `voice-of-customer`, `win-loss-analysis` |
| Get ready for Gartner, Forrester and others | `analyst-radar`, `analyst-briefing`, `analyst-evaluation` |
| Take a product to a new segment or market | `gtm-strategy` |
| Know what buyers object to and how to answer | `objection-library` |
| See how ChatGPT and other AI assistants describe you | `ai-visibility-audit` | a versioned question set, three runs per assistant, mention rates as n of N, wrong facts checked against the knowledge core and ranked by harm, actions by cause |
| Show what product marketing delivers | `pmm-impact-review` |
| Build or reset a product marketing function | `founding-pmm-plan` |
| Get the whole company to tell one story | `narrative-design` |
| Enable resellers and integrators | `partner-enablement` |

Three prompts to begin:

> Run a GTM Foundation Check for <company>.

> Set up our knowledge core.

> Prepare my meeting with <account>. Use our positioning and current proof, and flag anything that isn't approved.

### By team

| Team | What the skills do for them | Skills |
|---|---|---|
| Product | Brings customer conversations, lost deals and analyst feedback into product decisions | `voice-of-customer`, `win-loss-analysis`, `product-intake`, `launch-kit` |
| Marketing | Creates and checks content that sounds like you and makes no claim it can't prove | `content-writer`, `messaging-check`, `market-moment-campaign`, `thought-leadership` |
| Sales | Walks into better-prepared meetings with the right story, proof and answers | `deal-coach`, `sales-narrative`, `battlecard-update`, `business-case-narrative`, `story-bank`, `sales-qa` |
| Customer Success | Carries the sales promise into onboarding, adoption and expansion | `adoption-expansion`, `customer-story`, `rep-onboarding` |
| RevOps | Puts the ICP, signals and loss reasons into the CRM the same way everyone reads them | `icp-builder`, `abm-play`, `win-loss-analysis` |
| Leadership | Sees whether the foundation holds and decides on positioning, story and price | `foundation-check`, `strategic-narrative`, `pricing-packaging`, `analyst-radar` |

Skills write in the output language set in `00-company.md` (any language; English by default).

## Skills

| Step | Skill | Use it for |
|---|---|---|
| **Before step 1** | `foundation-check` | diagnosis before you scale: three buyer questions, gaps ranked by impact |
|  | `founding-pmm-plan` | build or reset a PMM function: ownership, 30/60/90 days, rhythm, hire or fractional |
| **1 · Build the knowledge core** | `knowledge-core-setup` | creates the knowledge core and runs the builder skills in order |
|  | `company-voice-profile` | company profile, strategy and voice (`00`) |
|  | `market-landscape` | category, shifts, how buyers buy, regional specifics, moments calendar (`07`) |
|  | `product-intake` | product knowledge and what may be said about the roadmap (`05`) |
|  | `customer-research` | interview guides, transcript analysis, jobs to be done, forces of switching |
|  | `customer-language-bank` | the words buyers use, ranked, next to the words we use (`08`) |
|  | `icp-builder` | ICP from your best customers, buying group, personas from buyer interviews (`01`) |
|  | `competitor-profile` | evidenced profiles of competitors and the status quo (`03`) |
|  | `proof-harvest` | proof library with approval status, expiry dates and the reference program (`04`) |
|  | `analyst-radar` | report calendar, analysts mapped by buyer influence, readiness (`06`) |
| **2 · Derive the foundations** | `positioning-workshop` | positioning and messaging after April Dunford, with audit and table-stakes test (`02`) |
|  | `strategic-narrative` | the core story: the default, the shift, the promised land, proof |
|  | `narrative-design` | bring one story into the organization and every surface: locate, own, compass, act |
|  | `gtm-strategy` | beachhead, motion chosen against deal economics, market entry, 90-day plan |
|  | `pricing-packaging` | value metric, packages built on willingness to pay, AI pricing, discount guardrails |
|  | `sales-narrative` | sales pitch, deck and demo story derived from the core story |
|  | `battlecard-update` | one card per competitor with deal counts and dated sources; a deal view for one rep; an outcome log |
|  | `objection-library` | every objection ranked by frequency, with the approved answer (`09`) |
|  | `story-bank` | twelve short, evidenced stories for sales and CS |
|  | `customer-story` | case studies with customer approval, in every format you need |
|  | `launch-kit` | tier, readiness by function, go/no-go, metrics and reviews at 30/90/180 days |
|  | `team-playbooks` | one page per team: what we say, the assets, the tasks and which skill does them |
| **3 · Use it every day** | `deal-coach` | deal prep and review: qualification with evidence, buying group, next steps |
|  | `business-case-narrative` | a one-page business case your champion can take to the CFO |
|  | `sales-qa` | answers for sales and CS, strictly from the knowledge core |
|  | `content-writer` | web pages, landing pages, emails and one-pagers in your voice, built on approved proof |
|  | `messaging-check` | review any asset, or all live surfaces for consistency, before it goes out |
|  | `persona-message-test` | pre-test messages against grounded personas of your buying group |
|  | `market-moment-campaign` | campaigns around regulation, reports or industry events |
|  | `abm-play` | accounts screened by ICP fit and dated signals, tiered to named capacity; one story for the buying group; DACH outreach rules; account metrics |
|  | `thought-leadership` | point of view and LinkedIn content without AI clichés |
|  | `rep-onboarding` | a ramp plan with gates at 30, 60 and 90 days |
|  | `partner-enablement` | resellers and integrators: joint value, playbook, certification, rules of engagement |
|  | `adoption-expansion` | milestones from your data, stalled customers by cause, value reviews in the customer's numbers, expansion only after value, churn by four causes |
|  | `analyst-briefing` | briefing kit timed to the slot, inquiry plan, and the review of what the analyst said or asked |
|  | `analyst-evaluation` | Magic Quadrant, Wave or MarketScape: criteria, evidence gaps, references, timeline |
| **Learn** | `win-loss-analysis` | why you win and lose, every reason backed by a quote |
|  | `voice-of-customer` | monthly synthesis of calls, tickets, NPS and reviews, with a brief for the product team |
|  | `competitive-radar` | weekly competitor moves with relevance and response |
|  | `ai-visibility-audit` | how AI assistants describe you and whether they shortlist you, repeatable |
|  | `pmm-impact-review` | what product marketing contributes: scorecard with honest attribution |
|  | `knowledge-core-refresh` | collects proposed changes, checks freshness and health, prepares the next version |
| **Across all steps** | `pmm-navigator` | where you stand and which skill comes next; routes requests |
|  | `skill-evaluation` | tests the skills against the example company and learns from sessions |

## Troubleshooting

- **Skills don't appear.** Start a new session. Check that the plugin is enabled (`/plugin` in Claude Code). If you downloaded the repository by hand, make sure hidden folders like `.claude` and `.claude-plugin` came with it.
- **A skill says the knowledge core is missing.** Run `knowledge-core-setup` first. Every skill reads `knowledge-core/governance.md` and `00-company.md` before it starts.
- **Outputs make claims you can't back up.** Add the proof to `04-proof-library.md` and mark it approved. Skills only use approved proof.
- **The prompt install can't reach GitHub.** Download the repository as a zip, unzip it into the project and ask Claude to follow `INSTALL.md` from there.

To remove the skills, uninstall the plugin in your client, or delete the skill folders from your agent's skills folder. Your `knowledge-core/` and `outputs/` stay untouched.

## Principles

1. **One knowledge core, no parallel truths.** Skills read from `knowledge-core/` and only propose changes back.
2. **Every statement has a source.** A deal, a call, a review or a dated web page. Otherwise it doesn't go into an output.
3. **People approve at the right level.** Teams approve variants of approved content themselves; anything new or risky goes to the team lead, the PMM lead or leadership.
4. **Fair to competitors, honest with analysts.** No disparagement, no promised placements.
5. **Capability, not dependency.** Your team runs the system and owns everything it builds.
6. **Checkable, not just plausible.** Every skill ends with a "Done when" list. Missing inputs are never filled silently, facts and assumptions are labelled, counts carry n, and volatile facts carry a date.

## Quality checks

```
python3 scripts/check-output.py --core knowledge-core outputs/<skill>/<file>.md
python3 scripts/lint-skills.py
```

`scripts/check-output.py` is a shortcut to the script that ships inside the `messaging-check` skill, so the check also works where only the skills are installed. It checks an output: header, open items with a recommendation, dates older than 90 days (30 for prices), claims like "leading" without a proof ID, vague counts, internal or expired proof, and words the glossary rules out. `lint-skills.py` checks that every skill has its sections, stays short and that its hand-offs are mirrored. Both support a review; they don't replace the Compass or the approval.

The scripts never run a skill. The test cases in [`evals/`](evals/) do: each case has an input, what the output must and must not include, and a pass condition, run against the fictional company in [`examples/kelvra/`](examples/kelvra/). Results go into `evals/results.md`. The `skill-evaluation` skill runs them and turns failures into fixes.

## Repository

| Path | Content |
|---|---|
| `skills/` | the skills, one folder each; `knowledge-core-setup/templates/` holds the knowledge core templates |
| `.claude/skills`, `.agents/skills`, `.github/skills` | links to `skills/` for Claude Code, Codex and Cursor, and GitHub Copilot |
| `.claude-plugin/` | the Claude Code plugin and marketplace manifests |
| `.codex-plugin/`, `.agents/` | the Codex plugin and marketplace manifests |
| `knowledge-core/` | your knowledge core, created by `knowledge-core-setup` |
| `outputs/` | drafts from the skills until they are approved |
| `docs/` | architecture, operating rhythm, 90-day rollout, credits |
| `scripts/` | `check-output.py` for outputs, `lint-skills.py` for the skills |
| `commands/`, `hooks/` | slash commands for the main jobs; the send guard |
| `evals/`, `examples/kelvra/` | test cases per skill; a fictional company with a filled knowledge core |
| `AGENTS.md`, `CONTRIBUTING.md`, `docs/skill-spec.md` | rules and the standard for changing or adding skills |
| `docs/connectors.md` | which tools fill which data category |
| `INSTALL.md` | installation steps that Claude follows from a single prompt |
| `CLAUDE.md` | working rules for Claude in this repository |
| `ROADMAP.md` | a rollout backlog you can turn into GitHub issues |

## Credits

These skills build on the work of April Dunford, Adele Revella, Madhavan Ramanujam, Winning by Design, William Zinsser and others, and on open-source skills by Corey Haines, Anthropic and the wider community. Full list: [`docs/inspiration.md`](docs/inspiration.md).

## License

[Apache 2.0](LICENSE). Free to use, change and share. Please keep the [NOTICE](NOTICE).

---

Built by [Cognivise](https://cognivise.io): fractional product marketing and analyst relations for B2B software. If you'd like help setting up the knowledge core or the skills for your team, get in touch.
