# Architektur

Das System hat fünf Ebenen. Jede hat eine klare Verantwortung und einen Owner.

## 1. Signale (Inputs)

| Quelle | Beispiele | Zugriff |
|---|---|---|
| CRM | Deals, Stages, Verlustgründe, Wettbewerber-Felder | Connector oder Export |
| Call-Aufzeichnungen | Transkripte von Discovery, Demo, Verhandlung | Connector oder Export |
| Kundenstimme | Support-Tickets, NPS-Kommentare, Interviews | Export |
| Markt | Wettbewerber-Websites, Preisseiten, Release-Notes, Stellenanzeigen, Reviews (G2, Peer Insights) | Websuche, Change Detection |
| Analysten | Gartner-Kalender, Market Guides, Briefing-Notizen | Websuche, manuell |
| Produkt | Roadmap, Release-Notes | Ablage |

## 2. GTM-Wissenskern (`knowledge-core/`)

Versionierte Markdown-Dateien im Repo. **Owner: Senior PMM.** Änderungen nur per Pull Request oder Freigabe.

- `00-company.md` – Unternehmen, Produkte, Sprache, Ton
- `01-icp-personas.md` – Zielkunden, Buying Center, Kaufanlässe
- `02-positioning-messaging.md` – Positionierung, Messaging-Architektur, Glossar
- `03-competitors/` – ein Profil je Wettbewerber
- `04-proof-library.md` – Kundenbelege, Zahlen, Zitate mit Freigabestatus
- `05-product-roadmap.md` – Produktwissen und kommunizierbare Roadmap
- `06-analyst-landscape.md` – Analysten, Reports, Termine, Briefing-Historie

## 3. Skills (`.claude/skills/`)

Zwei Gruppen:
- **Diagnose** (`foundation-check`) prüft vor dem Aufbau drei Bereiche aus Käufersicht – Positionierung und Kundennutzen, Zielkunden und Kaufanlass, Differenzierung und Belege – und bestimmt, welche Builder-Skills zuerst laufen.
- **Builder-Skills** bauen und erneuern den Wissenskern (Start: `knowledge-core-setup`). Sie schreiben Entwürfe; in `knowledge-core/` erst nach Freigabe.
- **Betriebs-Skills** nutzen den Wissenskern und liefern Insights, Messaging und Enablement an die Teams.
- **Story-Skills** leiten aus der freigegebenen Kern-Story (`strategic-narrative`) Pitch, Story-Bank, Kundenstories, Business Cases, Kampagnen, Thought Leadership und ABM-Plays ab.

Jeder Skill folgt demselben Aufbau:

| Abschnitt | Zweck |
|---|---|
| Auslöser | Wann der Skill läuft (Rhythmus oder Ereignis) |
| Inputs | Welche Dateien und Signale er liest |
| Schritte | Der Ablauf |
| Qualitätsregeln | Was ein Output erfüllen muss |
| Output | Format und Ablage |
| Freigabe | Wer prüft, bevor es verteilt wird |

## 4. Abnehmer

| Team | Bekommt | Kanal |
|---|---|---|
| Vertrieb | Battlecards, Deal-Coach, Sales-Q&A | CRM, Slack, Enablement-Tool |
| Marketing | Messaging, Launch-Kits, geprüfte Assets | Ablage, Projektmanagement |
| Produkt | Win/Loss, Kundenstimme, Wettbewerbs-Releases | Produkt-Review |
| CS & Führung | Monatsreport, Analysten-Radar | E-Mail, Board-Unterlagen |

## 5. Governance

Der Senior PMM priorisiert, hält den Rhythmus und gibt Neues frei (Stufe 2–3). Varianten freigegebener Inhalte geben Teams nach dem GTM-Kompass selbst frei (Stufe 0–1), damit PMM nicht zum Engpass wird. Details: [`operating-rhythm.md`](operating-rhythm.md), [`governance.md`](governance.md).

## Rückkopplung

Ergebnisse aus Deals (gewonnen, verloren, Einwände) fließen über CRM und Calls als neue Signale zurück. Dadurch lernt das System mit jedem Quartal.
