# Architecture

The system has five layers. Each has a clear job and an owner.

## 1. Signals (inputs)

| Source | Examples | Access |
|---|---|---|
| CRM | deals, stages, loss reasons, competitor fields | connector or export |
| Call recordings | transcripts of discovery, demo, negotiation | connector or export |
| Customer voice | support tickets, NPS comments, interviews, usage data | export |
| Market | competitor websites, pricing pages, release notes, job ads, reviews (G2, Peer Insights) | web search, change detection |
| Analysts | Gartner calendar, Market Guides, briefing notes | web search, manual |
| Product | roadmap, release notes | file storage |

## 2. The knowledge core (`knowledge-core/`)

Versioned Markdown files in your repository, created from templates by `knowledge-core-setup`. **Owner: the PMM lead.** Changes only by pull request or explicit approval.

- `governance.md`: the rules every skill follows (Compass, approval levels, data protection)
- `00-company.md`: company, strategy, products, language and voice
- `01-icp-personas.md`: ideal customers, buying group, triggers
- `02-positioning-messaging.md`: positioning, messaging architecture, core story, glossary
- `03-competitors/`: one profile per competitor
- `04-proof-library.md`: customer proof, numbers, quotes with approval status
- `05-product-roadmap.md`: product knowledge, packages and pricing, adoption milestones, communicable roadmap
- `06-analyst-landscape.md`: analysts, reports, dates, briefing history
- `07-market.md`: category, shifts with sources, how buyers buy, moments calendar

## 3. Skills (`.claude/skills/`)

Three steps and a loop, in this order:

- **Before step 1 · Diagnose.** `foundation-check` tests three areas from the buyer's point of view and decides which builder skills run first; `founding-pmm-plan` settles who owns what in product marketing.
- **Step 1 · Build the knowledge core.** Builder skills create the files in `knowledge-core/`, starting with `knowledge-core-setup`. They write drafts; `knowledge-core/` changes only after approval.
- **Step 2 · Derive the foundations.** Positioning, core story, GTM strategy, pricing, pitch, battlecards, objection library, story bank, customer stories and launch kits are derived from the approved core. `narrative-design` brings the story into the organization and onto every surface; `team-playbooks` translates it into one page per team.
- **Step 3 · Use it every day.** Teams apply the foundations to everyday tasks: deals, business cases, sales questions, content, campaigns, ABM, thought leadership, onboarding, partners, adoption and analyst work. `messaging-check` and `persona-message-test` check before anything goes out.
- **Learn.** `win-loss-analysis`, `voice-of-customer`, `competitive-radar` and `ai-visibility-audit` find what changed; `pmm-impact-review` shows what PMM contributed; `knowledge-core-refresh` collects every proposed change and prepares the next version of the core.

`pmm-navigator` shows at any point where a company stands and which skill comes next; `skill-evaluation` tests the skills against the fictional company in `examples/kelvra/` with the cases in `evals/`. The authoring standard is `docs/skill-spec.md`. Every skill names its step under its title.

Every skill follows the same structure:

| Section | Purpose |
|---|---|
| Step | which of the three steps (or the loop) it belongs to |
| Triggers | when the skill runs (rhythm or event) |
| Not for | which other skill to use instead |
| Inputs | which files and signals it reads |
| Steps | the procedure |
| Quality rules | what an output must meet |
| Done when | the checklist before handing over |
| Output | format and location |
| Works with | what it builds on and whom it hands off to |
| Approval | who reviews before it is shared |

## 4. Recipients

| Team | Receives | Channel |
|---|---|---|
| Sales | battlecards, deal coach, sales Q&A, pricing guardrails | CRM, Slack, enablement tool |
| Marketing | messaging, launch kits, reviewed assets | file storage, project management |
| Product | win/loss, customer voice, competitor releases, adoption gaps | product review |
| CS and leadership | adoption and expansion plans, monthly report, analyst radar | email, board materials |

## 5. Governance

The PMM lead prioritizes, keeps the rhythm and approves anything new (levels 2–3). Teams approve variants of approved content themselves using the GTM Compass (levels 0–1), so PMM doesn't become a bottleneck. Details: [`operating-rhythm.md`](operating-rhythm.md) and the governance template in `.claude/skills/knowledge-core-setup/templates/governance.md`.

## Feedback loop

Results from deals (won, lost, objections) and from customers (adoption, churn, expansion) flow back through the CRM and calls as new signals. Every output proposes changes to the knowledge core; `knowledge-core-refresh` collects them monthly and prepares a new version every quarter.

## How the skills hand off

Every skill ends with a **Works with** section: what it builds on and whom it hands off to. Read together, they form one chain. Research skills fill the knowledge core, builder skills turn it into approved positioning, story and proof, the apply skills use it in daily work, and `win-loss-analysis`, `voice-of-customer` and the radars feed what they learn back as proposed changes. `governance.md` maps every skill to its step.
