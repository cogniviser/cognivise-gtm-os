# Inspiration: offene Projekte auf GitHub

Stand: Dezember 2026. Recherche über die Websuche; die Repositories wurden noch nicht im Detail geprüft (Lizenz, Aktivität, Qualität vor Übernahme kontrollieren).

## PMM-Skills und Kontext-Muster

| Projekt | Was es ist | Was wir übernehmen |
|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Marketing-Skills inkl. `product-marketing-context` | Muster einer zentralen Kontextdatei, die alle Skills zuerst lesen |
| [PMA Product Marketing Skills Pack](https://www.productmarketingalliance.com/the-claude-skill-stack-for-product-marketing-bonus-article/) | 6 PMM-Skills: Kontext, Messaging, Kundenforschung, Wettbewerb, GTM-Planung, Pricing | Reihenfolge „Kontext zuerst“, Skills prüfen vorhandenen Kontext |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) (`marketing-strategy-pmm`) | PMM-Skill mit Dunford-Positionierung, Battlecards, Launch-Playbooks | Launch-Tiering, Battlecard-Struktur |
| [OpenClaudia/openclaudia-skills](https://github.com/OpenClaudia/openclaudia-skills) (`product-marketing`) | PMM-Skill mit Positionierungs- und Battlecard-Vorlagen | Vorlagen-Struktur für Battlecards |

## Vorbilder für die Builder-Skills (Aufbau des Wissenskerns)

Ausgewählt nach Verbreitung und Bewertung in Skill-Verzeichnissen (skills.sh, tessl, claudeskills.info), Stand Dezember 2026. Wir haben die Muster übernommen, nicht die Texte; alle Skills sind auf Deutsch neu geschrieben.

| Vorbild | Verbreitung | Übernommenes Muster | Unser Skill |
|---|---|---|---|
| [`product-marketing`](https://github.com/coreyhaines31/marketingskills/tree/main/skills/product-marketing) – coreyhaines31/marketingskills (MIT) | Repo mit rund 59.000 Sternen; Skill mit rund 92.000 Installationen laut skills.sh | Zwei Wege (Auto-Entwurf aus Quellen oder Interview), Version + Änderungshistorie, Kundensprache wörtlich, Anti-Persona | `knowledge-core-setup`, `company-voice-profile` |
| [`customer-research`](https://github.com/coreyhaines31/marketingskills/tree/main/skills/customer-research) – coreyhaines31 (MIT) | dito | Drei Modi, Extraktionsraster (JTBD, Auslöser, Alternativen), Kernzitate, Konfidenzstufen | `customer-research` |
| [`competitor-profiling`](https://github.com/coreyhaines31/marketingskills/tree/main/skills/competitor-profiling) – coreyhaines31 (MIT) | dito | Beobachtet / interpretiert / Bedeutung, „nicht gefunden ≠ nicht vorhanden“, keine Motive, datierte Rohdaten | `competitor-profile` |
| [`brand-voice`, `discover-brand`, `guideline-generation`](https://github.com/anthropics/knowledge-work-plugins) – Anthropic | offizielle Plugin-Sammlung | Orientierung vor Start, Plattform-Check, Bericht mit Widersprüchen und Lücken, „Wir sind / Wir sind nicht“, Stimme vs. Ton | `knowledge-core-setup`, `company-voice-profile` |
| [`ideal-customer-profile`, `interview-script`, `summarize-interview`](https://github.com/phuryn/pm-skills) – phuryn/pm-skills (MIT) | Repo mit rund 24.600 Sternen | ICP aus Forschungsdaten, Interviewleitfaden, Zusammenfassung | `icp-builder`, `customer-research` |
| [`icp-builder`](https://github.com/OpenClaudia/openclaudia-skills) – openclaudia (MIT) | Repo mit rund 600 Sternen | Annahmen vs. belegte Erkenntnisse kennzeichnen | `icp-builder` |
| [`positioning-craft`](https://skills.sh/menkesu/awesome-pm-skills/positioning-craft), [`positioning`](https://claudeskills.info/skills/guia-matthieu/clawfu-skills/positioning/) | Community-Skills | Dunfords Bausteine, Wahl der Positionierungsstrategie | `positioning-workshop` |

### Vertiefung Unternehmensprofil und ICP (Dezember 2026)

| Vorbild | Übernommenes Muster | Unser Skill / Vorlage |
|---|---|---|
| Adele Revella, Buyer Persona Institute: „5 Rings of Buying Insight“ (Marke des Instituts) | Personas als Kaufeinsicht statt Demografie: auslösende Priorität, Erfolgsfaktoren, Hürden, Kriterien, Kaufweg; Interviews mit Gewinnern, Verlierern und Status-quo-Käufern | `01` Teil B und C, `icp-builder/references/buyer-interview.md` |
| [Gartner: sechs Buying Jobs](https://www.gartner.com/en/sales/insights/b2b-buying-journey) | Kaufaufgaben statt linearer Journey; Konsens als eigene Aufgabe | `01` Teil B3 |
| Lafley/Martin „Playing to Win“, Rumelt „Good Strategy Bad Strategy“ | Fünf Entscheidungen inkl. bewusstem Verzicht; Diagnose → Leitlinie → Maßnahmen; „Was müsste wahr sein?“ | `00` Teil 3, `company-voice-profile/references/strategy-interview.md` |
| Geoffrey Moore „Crossing the Chasm“ | Brückenkopf-Segment | `01` A7 |
| [LeadMagic/gtm-skills](https://github.com/LeadMagic/gtm-skills) (MIT): `gtm-context`, `icp-scoring`, `icp-targeting-tiers` | GTM-Motion und Kennzahlen im Kontext, Ausschlussregeln, Sprachbank je Persona, Champion-Merkmale, Tiers nach Segment | `00` Teil 2, `01` A5 und C |
| [wondelai/skills](https://github.com/wondelai/skills) (MIT): `mom-test`, `jobs-to-be-done`, `good-strategy-bad-strategy` | Interviewregeln (Vergangenheit statt Meinung), Prüfung auf schwache Strategie | Interviewleitfäden |
| [chadboyda/agent-gtm-skills](https://github.com/chadboyda/agent-gtm-skills) `positioning-icp`, [extruct-ai/gtm-skills](https://github.com/extruct-ai/gtm-skills) `context-building` – **keine Lizenz angegeben** | Nur Ideen, kein Text: Passung und Kaufbereitschaft getrennt bewerten mit 2×2-Matrix; Hypothesen-Liste und Rückfluss aus Calls und Kampagnen | `01` A5 und Teil D, Modus „Laufend nachschärfen“ |

Noch nicht im Detail geprüft: ComposioHQ/awesome-claude-skills (Lead Research Assistant) und alirezarezvani/claude-skills (C-Level-Skills).

**Was wir ergänzt haben:** CRM-Kennzahlen als Beleg für jedes ICP-Merkmal, Belege mit Freigabestatus und Ablaufdatum, Kommunikationsregeln für die Roadmap, Workshop-Ablauf mit Vorab-Befragung, Test der Positionierung vor Freigabe, Freigabe-Pflicht vor dem Schreiben in den Wissenskern.

## Vorbilder für die Story- und B2B-Skills

Stand Dezember 2026. Übernommen wurden Muster und Prinzipien, keine Texte. Alle Skills sind auf Deutsch neu formuliert und an den Wissenskern gebunden.

| Vorbild | Übernommenes Muster | Unser Skill |
|---|---|---|
| Robin Karakash: öffentlich dokumentierte Challenger-Arbeit bei Mozilla Firefox ([„Challenge the default“, Mozilla-Blog](https://blog.mozilla.org/en/firefox/challenge-the-default-with-firefox/); [Interview onlinemarketing.de, 24.07.2024](https://onlinemarketing.de/?p=334132); [GTM10 Awards 2025](https://thegtm10.com/winners/)) | Den bequemen Standard als Gegner benennen, Wahl sichtbar machen, Alltagsanalogie, „relatable“ statt abstrakt, Timing an Marktmomenten (z. B. Digital Markets Act), Creator- und Partnerstimmen, Verbindung automatisierter und persönlicher Kontaktpunkte | `strategic-narrative`, `market-moment-campaign`, `abm-play` |
| Robin Karakash / Curious Altitudes: [Methode „Own Your Narrative“](https://www.curiousaltitudes.org/methode/) (abgerufen 05.12.2026) | Locate: im Umlauf befindliche Geschichten sammeln; Own: Erfolg als Ergebnis und Verhaltensänderung; Compass: Entscheidungsfilter mit drei Fragen; Swim: Teams entscheiden innerhalb der Story selbst, weniger Freigaben; drei Flughöhen | Narrativ-Inventar in `knowledge-core-setup`, Schritt 0 und Flughöhen in `strategic-narrative`, GTM-Kompass und Freigabestufen 0–3 (`docs/governance.md`, `messaging-check`) |
| Andy Raskin: öffentlich beschriebenes „Strategic Narrative“ | Wandel im Markt, Gewinner und Verlierer, gelobtes Land, Fähigkeiten, Belege | `strategic-narrative` |
| April Dunford: [„Sales-First Storytelling“](https://aprildunford.substack.com/p/sales-first-storytelling) und „Sales Pitch“ | Vertrieb braucht eine andere Story als Marketing: Insight, Kriterien, Wertthemen, Belege | `sales-narrative` |
| [Scale Venture Partners: „Selling through stories“](https://www.scalevp.com/resources/selling-through-stories-2) | Wenige Geschichten, die die meisten Situationen abdecken; Story-Bogen Held, Herausforderung, Lösung | `story-bank` |
| [`sales-enablement`, `social`, `public-relations`, `prospecting`](https://github.com/coreyhaines31/marketingskills) – coreyhaines31 (MIT) | Deck-Gerüst, Einwandbehandlung, ROI; Hook-Formeln und „No AI Tells“; Newsjacking; Prospecting | `sales-narrative`, `business-case-narrative`, `thought-leadership`, `market-moment-campaign`, `abm-play` |
| [`account-plan`, `stakeholder-map`, `account-tiering`, `deal-advance-gap`, `social-content-engine`](https://github.com/anthropics/knowledge-work-plugins) – Anthropic (Apache-2.0) | Buying-Center-Karte mit Lücken und Zugangswegen, Account-Tiers, Deal-Lücken, Content-Engine | `abm-play`, `business-case-narrative`, `thought-leadership` |

Keine der genannten Personen oder Organisationen ist mit diesem Projekt verbunden oder hat es geprüft.

**Was wir ergänzt haben:** Der Gegner ist immer der Default, nie ein Wettbewerber; jede Story verweist auf Proof-IDs; Kundenstories nur mit schriftlicher Freigabe; DSGVO und UWG im ABM; Analysten-Regel (keine Platzierung andeuten) auch in Kampagnen.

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
