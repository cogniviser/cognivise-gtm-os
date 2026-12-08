# Tools and connectors

The skills work with pasted material. Connected tools make them faster and fresher. Skills never name a vendor: they ask for a **category**, and you connect whichever tool your company uses (an MCP server or a connector in Claude).

| Category in the skills | What the skills use it for | Typical tools |
|---|---|---|
| `~~CRM` | deals, stages, loss reasons, contacts, accounts, expansion | Salesforce, HubSpot, Pipedrive, Twenty |
| `~~call recordings` | transcripts of discovery, demo, renewal and lost-deal calls | Gong, Chorus, Fireflies, Granola, tl;dv |
| `~~documents` | decks, briefs, research, approvals | Google Drive, SharePoint, Notion, Confluence |
| `~~product tracker` | releases, roadmap, feature requests | Jira, Linear, Productboard |
| `~~support` | tickets and help-center content | Zendesk, Intercom, Freshdesk |
| `~~team chat` | questions from sales, where answers are delivered | Slack, Microsoft Teams |
| `~~email` | drafts to customers and partners (never sent without a yes) | Gmail, Outlook |
| `~~web research` | competitor pages, regulators, analyst summaries, reviews | web search and fetch, Apify |
| `~~analytics` | page views, asset usage, campaign results | GA4, HubSpot, Matomo |
| `~~survey` | NPS, win/loss surveys, free text | Typeform, Qualtrics, Delighted |
| `~~strategy and outcomes` | goals, OKRs, initiatives the GTM work serves | onpath, spreadsheets |

## Rules

- **Read-only by default.** A skill reads from a connector; it writes or sends only after you confirm the exact text.
- **Pulled facts are drafts.** Each is tagged with category, tool and date (`[CRM: opportunity 0061, 2026-11-04]`) and enters the knowledge core only as an approved proposal.
- **Only what's needed.** Export the fields an analysis needs; no raw personal data in `outputs/`.
- **No credentials in the repository.** Each person signs in with their own account.
- **Paste always works.** If a connector is missing or fails, the skill says what it used and asks for the material instead.

## Which skills use which categories

| Skill | Categories |
|---|---|
| `win-loss-analysis`, `deal-coach`, `objection-library` | `~~CRM`, `~~call recordings` |
| `voice-of-customer`, `customer-language-bank`, `customer-research` | `~~call recordings`, `~~support`, `~~survey`, `~~web research` (reviews) |
| `competitor-profile`, `competitive-radar`, `market-landscape`, `ai-visibility-audit` | `~~web research` |
| `product-intake`, `launch-kit` | `~~product tracker`, `~~documents` |
| `sales-qa`, `team-playbooks` | `~~team chat`, `~~documents` |
| `pmm-impact-review`, `adoption-expansion` | `~~CRM`, `~~analytics` |
| `gtm-strategy`, `founding-pmm-plan` | `~~CRM`, `~~strategy and outcomes` |
| `analyst-briefing` | `~~web research` (analyst summaries, briefing rules), `~~documents`, `~~call recordings` |
