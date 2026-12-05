---
name: abm-play
description: Plant einen Account-Based-Play für B2B-Software - Account-Auswahl nach ICP und Signalen, Buying-Center-Karte, Story je Persona, abgestimmte Sequenz aus automatisierten und persönlichen Kontakten zwischen Marketing und Vertrieb. Verwenden bei ABM, Account-Based Marketing, Zielaccounts, Account-Plan für Neukunden, Multi-Threading oder Outbound-Play.
---

# ABM-Play

Ein ABM-Play erzählt einem Buying Center dieselbe Story aus mehreren Richtungen – je Rolle mit dem passenden Einstieg – und verbindet automatisierte Berührungspunkte mit persönlichen Gesprächen.

## Auslöser
- Quartalsplanung Neukundengeschäft, Tier-1-Accounts
- Signal bei einem Zielaccount (Stellenanzeige, Führungswechsel, Funding, Regulierung, Wettbewerberwechsel)
- Deal stockt, weil nur ein Kontakt eingebunden ist

## Inputs
- `01-icp-personas.md` (ICP, Anti-ICP, Buying Center, Auslöser)
- CRM: Accounts, Kontakte, Historie; Signale aus Tools (z. B. Apify, Intent-Daten) mit Quelle und Datum
- Kern-Story, `sales-narrative`, `story-bank`, `04-proof-library.md`

## Schritte
1. **Accounts wählen.** ICP-Passung (1–5) × Signalstärke (1–5) × Zugang (1–5). Tiers: 1:1 (bis 10), 1:wenige (bis 50), 1:viele.
2. **Signal belegen.** Pro Account: welches Signal, Quelle, Datum, Hypothese, was es bedeutet. Ohne Signal kein Tier 1.
3. **Buying Center kartieren.** Rollen aus 01: Entscheider, Champion, Nutzer, IT, Einkauf, Beeinflusser. Bekannte Kontakte, Lücken, Zugangswege.
4. **Story je Rolle.** Derselbe Kern, anderer Einstieg: Welcher Default schmerzt diese Rolle? Welche Zahl zählt? Welche Story aus der Story-Bank passt?
5. **Sequenz bauen.** 4–6 Wochen, Rollen parallel. Pro Schritt: Kanal, Absender (Marketing, AE, SDR, Führungskraft, Partner), automatisiert oder persönlich, Inhalt, Ziel. Persönlicher Kontakt dort, wo Vertrauen entsteht; Automatisierung dort, wo sie Relevanz skaliert.
6. **Übergaben regeln.** Welches Signal löst welchen nächsten Schritt aus, wer ist zuständig, in welchem Zeitfenster.
7. **Messen.** Abdeckung des Buying Centers, Antworten pro Rolle, Gespräche, Pipeline, Zeit bis zum ersten Termin.

## Qualitätsregeln
- Personalisierung nur mit echten, öffentlichen und belegten Beobachtungen. Nichts erfinden.
- DSGVO und UWG beachten: Rechtsgrundlage für Ansprache und Datennutzung klären, Opt-out respektieren, keine privaten Daten.
- Keine Herabsetzung von Wettbewerbern in der Ansprache.
- Jede Nachricht muss auch ohne Antwort einen Nutzen haben.

## Output
`outputs/abm-play/JJJJ-MM-TT-<tier-oder-account>.md`: Account-Liste mit Scoring und Signalen, Buying-Center-Karte, Story-Matrix, Sequenz, Übergaben, Messplan.

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2 für das Play-Design; einzelne Nachrichten innerhalb des freigegebenen Plays sind Stufe 0**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Vertriebsleitung, Marketingleitung, Senior PMM. Datenschutz bei neuen Datenquellen.

---
Inspiriert von den Skills `account-plan`, `stakeholder-map` und `account-tiering` (anthropics/knowledge-work-plugins, Apache-2.0), `prospecting` (coreyhaines31/marketingskills, MIT) sowie der öffentlich beschriebenen Verbindung von automatisierten und persönlichen Kontaktpunkten, für die Robin Karakash bei den GTM10 Awards 2025 ausgezeichnet wurde. Eigene Formulierung. Nicht mit den genannten Personen verbunden.
