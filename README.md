# Cognivise PMM AI Skills

**Give your AI a product marketing brain.**

Your AI is only as good as what it knows about your business. These open-source skills put your market, customer and product knowledge to work across your go-to-market teams: one shared understanding, applied to the work your teams do every day.

30 skills for Claude, built for B2B software companies. They work from one versioned **knowledge core** and follow clear **governance**, so every output is evidenced, on message and safe to use.

---

## How it works

```mermaid
flowchart TD
    T[Your GTM teams<br/>Product · Marketing · Sales · Customer Success · RevOps · Leadership]
    S[Cognivise PMM AI Skills<br/>30 skills in 8 categories]
    K[(Your shared knowledge<br/>market · customers · product · competition<br/>positioning · messaging · pricing · proof · analysts)]
    T <--> S
    S <--> K
    K -. Research · Validate · Apply · Learn .-> K
```

- **Knowledge core** (`knowledge-core/`): Markdown files for company, ICP and personas, positioning and messaging, competitors, proof, product and pricing, and analysts. Every skill reads it first.
- **Governance** (`knowledge-core/governance.md`): every claim needs approved proof, every market statement a source. The GTM Compass and four approval levels let teams move fast while new and risky content goes to the PMM lead.
- **Skills** (`.claude/skills/`): each with triggers, inputs, steps, quality rules, an output format and an approval level. Outputs are saved as drafts to `outputs/`.

## Install

### Option 1 · Ask Claude to install it

In Claude Code, or any Claude session with a terminal, paste this prompt:

```text
Install the Cognivise PMM AI Skills from https://github.com/cogniviser/cognivise-gtm-os into this project:
1. Clone the repository to a temporary folder.
2. Copy every folder in its .claude/skills/ into ./.claude/skills/ here. Ask me before overwriting a skill with the same name.
3. Run the knowledge-core-setup skill to create knowledge-core/ from its templates, and offer to add its block to CLAUDE.md.
4. List the installed skills and tell me where to start.
```

### Option 2 · Claude Code plugin

```text
/plugin marketplace add cogniviser/cognivise-gtm-os
/plugin install pmm-skills@cognivise
```

On Claude Code 2.1.275 or later, one line does both: `/plugin install pmm-skills --marketplace cogniviser/cognivise-gtm-os`. Skills are then available as `/pmm-skills:<skill-name>`, and Claude also picks them up automatically when a task matches.

### Option 3 · Use this repository as your workspace

Click **Use this template** (or fork it), clone your copy and open it in Claude Code. The skills in `.claude/skills/` load automatically and `CLAUDE.md` sets the working rules. Pull updates from this repository later with `git fetch` and `git merge`.

### Option 4 · Claude on the web or desktop

Zip each skill folder you want (the folder name must match the skill name) and upload it under **Customize → Skills → Upload a skill**. Keep your knowledge core files in a Claude Project so the skills can read them.

```bash
mkdir -p dist && cd .claude/skills && for d in */; do zip -qr "../../dist/${d%/}.zip" "$d"; done
```

## Start here

1. **"Run a GTM Foundation Check for <company>."** `foundation-check` tells you whether positioning, target customers and proof hold up, and which gaps slow growth most.
2. **"Set up our knowledge core."** `knowledge-core-setup` creates the files and runs the builder skills in the right order.
3. **Use it every day:** "Prepare my meeting with <account>", "Check this landing page", "Update the battlecard for <competitor>", "Why did we lose deals last month?"

Skills write in the output language set in `00-company.md` (any language; English by default).

## Skills

| Category | Skill | Use it for |
|---|---|---|
| **Market and customer intelligence** | `customer-research` | interview guides, transcript analysis, jobs to be done, customer language |
| | `icp-builder` | ICP from your best customers, buying group, personas from buyer interviews |
| | `voice-of-customer` | monthly synthesis of calls, tickets, NPS and reviews |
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
| | `rep-onboarding` | a four-week ramp plan with exercises and a knowledge check |
| | `abm-play` | account-based plays with signals, buying group map and sequence |
| | `thought-leadership` | point of view and LinkedIn content without AI clichés |
| **Adoption and expansion** | `adoption-expansion` | desired outcomes, value milestones, feature adoption, expansion paths, value reviews |
| **Analyst relations** | `analyst-radar` | report calendar, readiness and briefing storyline for Gartner, Forrester and others |
| **Knowledge core** | `knowledge-core-setup` | creates and maintains the knowledge core, runs the builder skills |
| | `proof-harvest` | proof library with approval status and expiry dates |

## Principles

1. **One knowledge core, no parallel truths.** Skills read from `knowledge-core/` and only propose changes back.
2. **Every statement has a source.** A deal, a call, a review or a dated web page. Otherwise it doesn't go into an output.
3. **People approve at the right level.** Teams approve variants of approved content themselves; anything new or risky goes to the team lead, the PMM lead or leadership.
4. **Fair to competitors, honest with analysts.** No disparagement, no promised placements.
5. **Capability, not dependency.** Your team runs the system and owns everything it builds.

## Repository

| Path | Content |
|---|---|
| `.claude/skills/` | the 30 skills; `knowledge-core-setup/templates/` holds the knowledge core templates |
| `.claude-plugin/` | the plugin marketplace manifest |
| `knowledge-core/` | your knowledge core, created by `knowledge-core-setup` |
| `outputs/` | drafts from the skills until they are approved |
| `docs/` | architecture, operating rhythm, 90-day rollout, credits |
| `CLAUDE.md` | working rules for Claude in this repository |
| `ROADMAP.md` | a rollout backlog you can turn into GitHub issues |

## Credits

These skills build on the work of April Dunford, Adele Revella, Madhavan Ramanujam, Winning by Design, William Zinsser and others, and on open-source skills by Corey Haines, Anthropic and the wider community. Full list: [`docs/inspiration.md`](docs/inspiration.md).

## License

[Apache 2.0](LICENSE). Free to use, change and share. Please keep the [NOTICE](NOTICE).

---

Built by [Cognivise](https://cognivise.io): fractional product marketing and analyst relations for B2B software. If you'd like help setting up the knowledge core or the skills for your team, get in touch.
