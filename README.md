# Cognivise PMM AI Skills

**Give your AI a product marketing brain.**

Your AI is only as good as what it knows about your business. These open-source skills put your market, customer and product knowledge to work across your go-to-market teams: one shared understanding, applied to the work your teams do every day.

31 skills for Claude, built for B2B software companies. They work from one versioned **knowledge core** and follow clear **governance**, so every output is evidenced, on message and safe to use.

---

## How it works

![Your shared knowledge feeds the Cognivise PMM AI Skills, which your go-to-market teams use. What the teams learn flows back: research, validate, apply, learn.](docs/assets/how-it-works.png)

- **Knowledge core** (`knowledge-core/`): Markdown files for the company, customers (ICP and personas), positioning and messaging, competition, proof, product and pricing, analysts and the market. Every skill reads it first.
- **Governance** (`knowledge-core/governance.md`): every claim needs approved proof, every market statement a source. The GTM Compass and four approval levels let teams move fast while new and risky content goes to the PMM lead.
- **Skills** (`.claude/skills/`): each with triggers, inputs, steps, quality rules, an output format and an approval level. Outputs are saved as drafts to `outputs/`.
- **Handoffs:** every skill ends with "Works with": what it builds on and whom it hands off to.
- **The loop:** research, validate, apply, learn. Research skills gather evidence, validation turns it into approved knowledge, teams apply it every day, and what they learn flows back as proposed changes. The full mapping is in `governance.md`.

## Install

### Option 1 · Ask Claude to install it (easiest)

Paste this prompt into Claude Code, or into Claude on the web or desktop:

```text
Install the Cognivise PMM AI Skills: https://github.com/cogniviser/cognivise-gtm-os/blob/main/INSTALL.md
```

Claude reads [`INSTALL.md`](INSTALL.md) and does the rest. In a project folder it copies the skills into `.claude/skills/`. In the Claude app it packages them for upload. Use the same prompt with "Update" instead of "Install" to get new versions later.

### Option 2 · Claude Code plugin

```text
/plugin marketplace add cogniviser/cognivise-gtm-os
/plugin install pmm-skills@cognivise
```

Start a new session afterwards. Skills are available as `/pmm-skills:<skill-name>`, and Claude also picks them up automatically when a task matches.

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

### Option 4 · Use this repository as your workspace

Click **Use this template** (or fork it), clone your copy and open it in Claude Code. The skills in `.claude/skills/` load automatically and `CLAUDE.md` sets the working rules. Pull updates from this repository later with `git fetch` and `git merge`.

### Option 5 · Claude on the web or desktop

Zip each skill folder you want (the folder name must match the skill name) and upload it under **Customize → Skills → Upload a skill**. Keep your knowledge core files in a Claude Project so the skills can read them.

```bash
mkdir -p dist && cd .claude/skills && for d in */; do zip -qr "../../dist/${d%/}.zip" "$d"; done
```

## Start with a task

Describe what you want to achieve. Claude picks the matching skill, or you name it directly.

| You want to | Start with |
|---|---|
| Know whether your GTM foundation holds before you scale | `foundation-check` |
| Set up the shared knowledge every skill reads | `knowledge-core-setup` |
| Sharpen positioning and the story your teams tell | `positioning-workshop`, `strategic-narrative` |
| Prepare a deal, a pitch or a business case | `deal-coach`, `sales-narrative`, `business-case-narrative` |
| Keep up with competitors and win more often | `competitor-profile`, `battlecard-update`, `win-loss-analysis` |
| Write a landing page, an email or a one-pager | `content-writer` |
| Check copy before it goes live | `messaging-check` |
| Bring the market into product decisions | `voice-of-customer`, `win-loss-analysis` |
| Get ready for Gartner, Forrester and others | `analyst-radar` |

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

| Category | Skill | Use it for |
|---|---|---|
| **Market and customer intelligence** | `customer-research` | interview guides, transcript analysis, jobs to be done, customer language |
| | `icp-builder` | ICP from your best customers, buying group, personas from buyer interviews |
| | `voice-of-customer` | monthly synthesis of calls, tickets, NPS and reviews, with a brief for the product team |
| | `win-loss-analysis` | why you win and lose, every reason backed by a quote |
| **Competitive intelligence** | `competitor-profile` | evidenced competitor profiles: observed, interpreted, what it means |
| | `competitive-radar` | weekly competitor moves with relevance and response |
| | `battlecard-update` | one-page battlecards from radar and win/loss evidence |
| **Positioning and messaging** | `company-voice-profile` | company profile, strategy and voice (`00-company.md`) |
| | `positioning-workshop` | positioning and messaging architecture after April Dunford |
| | `strategic-narrative` | the core story: the default, the shift, the promised land, proof |
| | `messaging-check` | review any asset against Compass, story, proof and voice |
| | `persona-message-test` | pre-test messages against the personas in your buying group |
| **Pricing and packaging** | `pricing-packaging` | value metric, packages built on willingness to pay, discount guardrails, price story |
| **GTM and product launches** | `foundation-check` | diagnosis before you scale: three buyer questions, gaps ranked by impact |
| | `product-intake` | product knowledge and what may be said about the roadmap |
| | `launch-kit` | tiering, message, sales and CS enablement, channel plan |
| | `market-moment-campaign` | campaigns around regulation, reports or industry events |
| **Sales and marketing enablement** | `sales-narrative` | sales pitch and deck derived from the core story |
| | `deal-coach` | deal prep: buying group, objections, competition, next steps |
| | `business-case-narrative` | a one-page business case your champion can take to the CFO |
| | `story-bank` | twelve short, evidenced stories for sales and CS |
| | `customer-story` | case studies with customer approval, in every format you need |
| | `sales-qa` | answers for sales and CS, strictly from the knowledge core |
| | `content-writer` | web pages, landing pages, emails and one-pagers in your voice, built on approved proof |
| | `rep-onboarding` | a four-week ramp plan with exercises and a knowledge check |
| | `abm-play` | account-based plays with signals, buying group map and sequence |
| | `thought-leadership` | point of view and LinkedIn content without AI clichés |
| **Adoption and expansion** | `adoption-expansion` | desired outcomes, value milestones, feature adoption, expansion paths, value reviews |
| **Analyst relations** | `analyst-radar` | report calendar, readiness and briefing storyline for Gartner, Forrester and others |
| **Knowledge core** | `knowledge-core-setup` | creates and maintains the knowledge core, runs the builder skills |
| | `proof-harvest` | proof library with approval status and expiry dates |

## Troubleshooting

- **Skills don't appear.** Start a new session. Check that the plugin is enabled (`/plugin` in Claude Code). If you downloaded the repository by hand, make sure hidden folders like `.claude` and `.claude-plugin` came with it.
- **A skill says the knowledge core is missing.** Run `knowledge-core-setup` first. Every skill reads `knowledge-core/governance.md` and `00-company.md` before it starts.
- **Outputs make claims you can't back up.** Add the proof to `04-proof-library.md` and mark it approved. Skills only use approved proof.
- **The prompt install can't reach GitHub.** Download the repository as a zip, unzip it into the project and ask Claude to follow `INSTALL.md` from there.

To remove the skills, uninstall the plugin in your client, or delete the skill folders from `.claude/skills/`. Your `knowledge-core/` and `outputs/` stay untouched.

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

`scripts/check-output.py` is a shortcut to the script that ships inside the `messaging-check` skill, so the check also works where only the skills are installed. It checks an output: header, open items with a recommendation, dates older than 90 days (30 for prices), claims like "leading" without a proof ID, vague counts, internal or expired proof, and words the glossary rules out. `lint-skills.py` checks that every skill has its sections and that its hand-offs point to skills that exist. Both support a review; they don't replace the Compass or the approval.

## Repository

| Path | Content |
|---|---|
| `.claude/skills/` | the 31 skills; `knowledge-core-setup/templates/` holds the knowledge core templates |
| `.claude-plugin/` | the Claude Code plugin and marketplace manifests |
| `.codex-plugin/`, `.agents/` | the Codex plugin and marketplace manifests |
| `knowledge-core/` | your knowledge core, created by `knowledge-core-setup` |
| `outputs/` | drafts from the skills until they are approved |
| `docs/` | architecture, operating rhythm, 90-day rollout, credits |
| `scripts/` | `check-output.py` for outputs, `lint-skills.py` for the skills |
| `INSTALL.md` | installation steps that Claude follows from a single prompt |
| `CLAUDE.md` | working rules for Claude in this repository |
| `ROADMAP.md` | a rollout backlog you can turn into GitHub issues |

## Credits

These skills build on the work of April Dunford, Adele Revella, Madhavan Ramanujam, Winning by Design, William Zinsser and others, and on open-source skills by Corey Haines, Anthropic and the wider community. Full list: [`docs/inspiration.md`](docs/inspiration.md).

## License

[Apache 2.0](LICENSE). Free to use, change and share. Please keep the [NOTICE](NOTICE).

---

Built by [Cognivise](https://cognivise.io): fractional product marketing and analyst relations for B2B software. If you'd like help setting up the knowledge core or the skills for your team, get in touch.
