# Cognivise GTM OS

**Ein AI-gestütztes, von Product Marketing gesteuertes Go-to-Market-System für B2B-Softwareanbieter.**

Senior-PMM-Führung plus ein System aus Wissenskern und Skills, das Vertrieb, Marketing, Produkt, Customer Success und Führung mit derselben Story versorgt – und das beim Kunden bleibt.

> Status: Entwurf v0.1 · Sprache: Deutsch (Outputs Deutsch oder Englisch, siehe `CLAUDE.md`)

---

## Die Idee in einem Satz

Ihr PMM arbeitet auf Senior-Niveau – mit Senior-Führung und einem System, das bleibt.

## Blaupause und Installationen

Dieses Repo ist die **Blaupause**: Skills, Vorlagen, Governance – ohne Kundendaten. Jedes Unternehmen bekommt eine eigene **Installation** `<firma>-pmm-os`, die Updates aus der Blaupause holt.

| Installation | Zweck |
|---|---|
| [`cognivise-pmm-os`](https://github.com/cogniviser/cognivise-pmm-os) | Cognivise selbst – der erste Kunde des Systems |

Anleitung: `docs/instance.md` in jeder Installation. Verbesserungen an Skills entstehen hier, nie in einer Installation.

## Architektur

```mermaid
flowchart TD
    subgraph S[Signale]
        S1[CRM & Calls<br/>Deals, Gespräche]
        S2[Markt<br/>Wettbewerb, Reviews]
        S3[Analysten<br/>Kalender, Reports]
    end
    K[(GTM-Wissenskern<br/>ICP · Story · Wettbewerb · Belege · Roadmap)]
    subgraph SK[Skills]
        I[Insight-Skills<br/>Radar, Win/Loss, VoC, Analysten]
        M[Message-Skills<br/>Messaging-Check, Battlecards, Launch-Kit, Persona-Test]
        E[Enablement-Skills<br/>Deal-Coach, Sales-Q&A, Onboarding]
        ST[Story-Skills<br/>Kern-Story, Pitch, Story-Bank, ABM]
    end
    subgraph T[Teams]
        T1[Vertrieb]
        T2[Marketing]
        T3[Produkt]
        T4[CS & Führung]
    end
    G{{Senior PMM steuert<br/>Freigabe · Rhythmus · KPIs}}
    S1 --> K
    S2 --> K
    S3 --> K
    K --> I & M & E & ST
    I & M & E & ST --> T1 & T2 & T3 & T4
    G -.-> K
    G -.-> SK
    T1 -. Ergebnisse als neue Signale .-> S1
```

Details: [`docs/architecture.md`](docs/architecture.md)

## Aufbau des Repos

| Ordner | Inhalt |
|---|---|
| `knowledge-core/` | Der Wissenskern: die einzige freigegebene Quelle für ICP, Positionierung, Wettbewerb, Belege, Roadmap und Analysten |
| `.claude/skills/` | 28 Skills: 1 zur Diagnose, 8 zum Aufbau des Wissenskerns, 11 für den Betrieb, 8 für Story und B2B-Plays – jeweils mit Inputs, Schritten, Qualitätsregeln, Output und Freigabe |
| `outputs/` | Ergebnisse der Skills (Entwürfe), bis sie freigegeben und in Zielsysteme übertragen sind |
| `docs/` | Architektur, Betriebsrhythmus, 90-Tage-Aufbau, Governance & DSGVO, Inspirationen |
| `CLAUDE.md` | Verbindliche Regeln für den AI-Agenten in diesem Repo |
| `ROADMAP.md` | Aufbau-Backlog (Vorlage für GitHub Issues / Project Board) |

## Skill-Katalog

### Diagnose vor dem Aufbau

| Skill | Frage | Ergebnis |
|---|---|---|
| `foundation-check` | Trägt das Fundament? Drei Käuferfragen und die Aufgabe von Product Marketing dazu: „Was bringt mir das?“ → **Positionierung und Kundennutzen** · „Warum jetzt?“ → **Zielkunden und Kaufanlass** · „Warum dieser Anbieter?“ → **Differenzierung und Belege** | Erkenntnis in 1–2 Sätzen, Ampel je Bereich, die fünf größten Lücken – wirtschaftlich priorisiert nach der Wachstumskennzahl, die sie bremsen –, 90-Tage-Plan. Die Lücken bestimmen, welche Builder-Skills zuerst laufen |

### Wissenskern aufbauen (Builder-Skills)

Start immer mit `knowledge-core-setup` – er prüft den Bestand, sichtet Quellen und ruft die anderen in dieser Reihenfolge auf:

| # | Skill | Baut | Methode |
|---|---|---|---|
| 0 | `knowledge-core-setup` | Steuerung, Discovery-Bericht, Lückenliste | Auto-Entwurf aus Quellen oder Interview; Freigabe vor dem Schreiben |
| 1 | `company-voice-profile` | `00-company.md` | GTM-Motion mit Kennzahlen, Strategie aus dem GF-Interview (Diagnose, fünf Entscheidungen, Annahmen), Haltung, Ton aus echten Texten |
| 2 | `product-intake` | `05-product-roadmap.md` | Funktionen, Integrationen, Kommunikationsregeln für die Roadmap |
| 3 | `customer-research` | Grundlage für 01, 02, 04 | Drei Modi, JTBD, Wechselkräfte, Kundensprache, Konfidenzstufen |
| 4 | `icp-builder` | `01-icp-personas.md` | ICP aus den besten Kunden, Passung und Kaufbereitschaft getrennt, Brückenkopf, fünf Kaufeinsichten aus Käuferinterviews, Kaufaufgaben, qualitative Personas |
| 5 | `competitor-profile` | `03-competitors/` | Beobachtet / interpretiert / Bedeutung, datierte Rohdaten |
| 6 | `proof-harvest` | `04-proof-library.md` | Belege mit Status, Ablaufdatum und Freigabe-Anfrage |
| 7 | `positioning-workshop` | `02-positioning-messaging.md` | April Dunfords Bausteine, Workshop, Test vor Freigabe |
| 8 | `analyst-radar` (Erstaufbau) | `06-analyst-landscape.md` | Reports, Autoren, Peer Insights, Referenzen |

### Wissenskern nutzen (Betriebs-Skills)

| Bereich | Skill | Rhythmus | Abnehmer |
|---|---|---|---|
| Insight | `competitive-radar` | wöchentlich | PMM, Vertrieb, Produkt |
| Insight | `win-loss-analysis` | monatlich / nach großen Deals | Vertrieb, Produkt, Führung |
| Insight | `voice-of-customer` | monatlich | Produkt, CS, PMM |
| Insight | `analyst-radar` | monatlich + vor Bewertungszyklen | Führung, PMM |
| Message | `messaging-check` | bei jedem neuen Asset | Marketing, Vertrieb |
| Message | `battlecard-update` | nach Radar / Win-Loss | Vertrieb |
| Message | `launch-kit` | pro Release | Marketing, Vertrieb, CS |
| Message | `persona-message-test` | vor Kampagnen / Launches | Marketing, PMM |
| Enablement | `deal-coach` | pro Deal auf Anfrage | Vertrieb |
| Enablement | `sales-qa` | laufend | Vertrieb, CS |
| Enablement | `rep-onboarding` | pro neuem Mitarbeitenden | Vertrieb, CS |

### Story und B2B-Plays (Story-Skills)

Eine Kern-Story im Stil „Challenge the Default“: Der Gegner ist der bequeme Standard, nicht der Wettbewerber; der Kunde ist der Held. Alle anderen Story-Skills leiten aus der freigegebenen Kern-Story ab.

| Skill | Liefert | Abnehmer |
|---|---|---|
| `strategic-narrative` | Kern-Story: Default, Wandel, Analogie, gelobtes Land, Belege, Haltung – in 1 Satz, 30 s, 2 min, 10 Folien | Führung, alle Teams |
| `sales-narrative` | Sales Pitch und Deck: Insight-Einstieg, Wertthemen mit Belegen, Einwände, Persona-Varianten, Demo-Story | Vertrieb |
| `story-bank` | Höchstens 12 kurze, belegte Geschichten je Situation, Persona und Einwand | Vertrieb, CS |
| `customer-story` | Fallstudie mit Interviewleitfaden und Fassungen für Website, Vertrieb, LinkedIn, Analysten | Marketing, Vertrieb, AR |
| `business-case-narrative` | Einseiter für CFO und Geschäftsführung: Kosten des Status quo, Wert in Spannen, Risiken | Champion, Vertrieb |
| `market-moment-campaign` | Kampagne entlang eines Marktmoments (Regulierung, Report, Messe) mit Creator- und Partnerstimmen | Marketing |
| `thought-leadership` | Point of View, Themensäulen und LinkedIn-Redaktionsplan ohne AI-Floskeln | Gründer, Führung |
| `abm-play` | Account-Auswahl nach Signalen, Buying-Center-Karte, Story je Rolle, Sequenz aus automatisierten und persönlichen Kontakten | Vertrieb, Marketing |

## Schnellstart

**Claude Code**

```bash
git clone <repo-url> && cd cognivise-gtm-os
claude .
# dann z. B.:
# "Mach einen GTM-Fundament-Check für <firma.de>" (startet foundation-check)
# "Baue den Wissenskern für <firma.de> auf" (startet knowledge-core-setup)
# "Führe den Skill competitive-radar für die letzten 7 Tage aus"
# "Entwickle unsere Kern-Story" (startet strategic-narrative)
```

Die Skills unter `.claude/skills/` werden automatisch erkannt.

**Claude (Web/Desktop) mit Projekten**

1. Projekt anlegen, `CLAUDE.md` als Projektanweisung hinterlegen.
2. Dateien aus `knowledge-core/` als Projektwissen hochladen.
3. Skills als Skill-Pakete hinzufügen oder einzelne `SKILL.md` bei Bedarf einfügen.
4. Connectors für CRM, Call-Aufzeichnung, Slack und Ablage verbinden, wo verfügbar.

## Prinzipien

1. **Ein Wissenskern, keine Parallelwahrheiten.** Skills lesen aus `knowledge-core/` und schreiben nur Änderungsvorschläge zurück.
2. **Jede Aussage hat eine Quelle.** Deal, Call, Review, Webseite – sonst gehört sie nicht in einen Output.
3. **Mensch gibt frei – auf der richtigen Stufe.** Jeder Output besteht den GTM-Kompass (passt zu uns, stützt die Story, zahlt auf ein Ziel ein). Teams geben Varianten freigegebener Inhalte selbst frei (Stufe 0); Neues und Riskantes geht an Team-Leitung, Senior PMM oder Führung (Stufe 1–3). Details: [`docs/governance.md`](docs/governance.md).
4. **Kompetenz statt Abhängigkeit.** Das interne Team betreibt das System nach der Übergabe selbst.
5. **DSGVO by design.** Siehe [`docs/governance.md`](docs/governance.md).

## Inspiration

Welche offenen Projekte wir als Vorlage genutzt haben und was uns unterscheidet: [`docs/inspiration.md`](docs/inspiration.md)

---

© Cognivise · Vertraulich, nur für Kundenprojekte
