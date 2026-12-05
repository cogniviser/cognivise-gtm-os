# Inspiration: offene Projekte auf GitHub

Stand: Dezember 2026. Recherche über die Websuche; die Repositories wurden noch nicht im Detail geprüft (Lizenz, Aktivität, Qualität vor Übernahme kontrollieren).

## PMM-Skills und Kontext-Muster

| Projekt | Was es ist | Was wir übernehmen |
|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Marketing-Skills inkl. `product-marketing-context` | Muster einer zentralen Kontextdatei, die alle Skills zuerst lesen |
| [PMA Product Marketing Skills Pack](https://www.productmarketingalliance.com/the-claude-skill-stack-for-product-marketing-bonus-article/) | 6 PMM-Skills: Kontext, Messaging, Kundenforschung, Wettbewerb, GTM-Planung, Pricing | Reihenfolge „Kontext zuerst“, Skills prüfen vorhandenen Kontext |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) (`marketing-strategy-pmm`) | PMM-Skill mit Dunford-Positionierung, Battlecards, Launch-Playbooks | Launch-Tiering, Battlecard-Struktur |
| [OpenClaudia/openclaudia-skills](https://github.com/OpenClaudia/openclaudia-skills) (`product-marketing`) | PMM-Skill mit Positionierungs- und Battlecard-Vorlagen | Vorlagen-Struktur für Battlecards |

## GTM-Skill-Bibliotheken

| Projekt | Was es ist | Was wir übernehmen |
|---|---|---|
| [KarlRaf/gtm-starter-kit](https://github.com/KarlRaf/gtm-starter-kit) | Claude-Code-Repo mit Kontext-Vorlagen, Skills, Setup-Skill und Beispiel | Repo-Aufbau, Setup-Skill zum Befüllen des Kontexts |
| [clickscience/gtm-ai](https://github.com/clickscience/gtm-ai) | Portable GTM-Skill-Bibliothek nach Rolle und Phase | Skill-Empfehlungen je Unternehmensphase |
| [GTMify/aigtm](https://github.com/GTMify/aigtm) | 61 GTM-Skills mit Copy-Paste-Prompts für Cowork | Skill zusätzlich als einfacher Prompt nutzbar |
| [manojbajaj95/claude-gtm-plugin](https://github.com/manojbajaj95/claude-gtm-plugin) | 54 GTM-Skills als Claude-Plugin | Paketierung als Plugin für die Verteilung an Kunden |
| [gtmagents/gtm-agents](https://github.com/gtmagents/gtm-agents) | Sammlung von GTM-Agenten und Plugins für Claude Code | Orchestrierung mehrerer Skills |
| [athina-ai/goose-skills](https://github.com/athina-ai/goose-skills) | 100+ GTM-Skills inkl. Wettbewerbsbeobachtung | Ideen für weitere Insight-Skills |
| [gtm-skills/gtm](https://github.com/gtm-skills/gtm) | Prompts, Agenten und MCP-Server für B2B-GTM | MCP-Ansatz für Tool-Anbindung |

## Wettbewerbs- und Win/Loss-Analyse

| Projekt | Was es ist | Was wir übernehmen |
|---|---|---|
| [warpdotdev/competitive-intelligence-agent-oss](https://github.com/warpdotdev/competitive-intelligence-agent-oss) | Agent, der Websites, Preise, Ankündigungen und Reviews nach Zeitplan beobachtet | Zeitgesteuerter Radar mit Skill-Datei |
| [asmuelle/flank](https://github.com/asmuelle/flank) | Wettbewerbsbeobachtung und Battlecards mit LLM für B2B SaaS | Verbindung Radar → Battlecard |
| [Keerthivasan-Venkitajalam/competitor-monitor](https://github.com/Keerthivasan-Venkitajalam/competitor-monitor) | Lokale CI-Plattform, optional mit lokalem LLM | Datenschutzfreundliche Variante |
| [Claap Win/Loss Analyzer](https://www.claap.io/agent-gallery/winloss-analyzer) (kein Repo) | Agent: CRM-Deals + Transkripte → Win/Loss mit wörtlichen Belegen → Slack | Regel „jeder Grund mit Zitat belegt“ |
| [Drata: AI Win-Loss Pipeline](https://drata.com/blog/building-ai-win-loss-intelligence-pipeline) (Blog) | Win/Loss als Systemaufgabe mit Rückverfolgbarkeit jeder Aussage | Quellenpflicht und Nachvollziehbarkeit |

## Was diese Projekte nicht abdecken – unser Unterschied

1. **Senior-Governance:** Freigabestufen, Owner für den Wissenskern, Betriebsrhythmus über alle Teams.
2. **Ein versionierter Wissenskern** statt einzelner Kontextdateien pro Tool.
3. **Analyst Relations** als eigener Insight-Strang.
4. **DACH und DSGVO**: Sprache, Käuferverhalten, Datenschutz von Anfang an.
5. **Übergabe ans Kundenteam** als festes Ziel, nicht Dauerabhängigkeit.
