# Cognivise GTM OS

**Ein AI-gestütztes, von Product Marketing gesteuertes Go-to-Market-System für B2B-Softwareanbieter.**

Senior-PMM-Führung plus ein System aus Wissenskern und Skills, das Vertrieb, Marketing, Produkt, Customer Success und Führung mit derselben Story versorgt – und das beim Kunden bleibt.

> Status: Entwurf v0.1 · Sprache: Deutsch (Outputs Deutsch oder Englisch, siehe `CLAUDE.md`)

---

## Die Idee in einem Satz

Ihr PMM arbeitet auf Senior-Niveau – mit Senior-Führung und einem System, das bleibt.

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
    K --> I & M & E
    I & M & E --> T1 & T2 & T3 & T4
    G -.-> K
    G -.-> SK
    T1 -. Ergebnisse als neue Signale .-> S1
```

Details: [`docs/architecture.md`](docs/architecture.md)

## Aufbau des Repos

| Ordner | Inhalt |
|---|---|
| `knowledge-core/` | Der Wissenskern: die einzige freigegebene Quelle für ICP, Positionierung, Wettbewerb, Belege, Roadmap und Analysten |
| `.claude/skills/` | Elf Skills – wiederverwendbare Abläufe mit Inputs, Schritten, Qualitätsregeln, Output und Freigabe |
| `outputs/` | Ergebnisse der Skills (Entwürfe), bis sie freigegeben und in Zielsysteme übertragen sind |
| `docs/` | Architektur, Betriebsrhythmus, 90-Tage-Aufbau, Governance & DSGVO, Inspirationen |
| `CLAUDE.md` | Verbindliche Regeln für den AI-Agenten in diesem Repo |
| `ROADMAP.md` | Aufbau-Backlog (Vorlage für GitHub Issues / Project Board) |

## Skill-Katalog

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

## Schnellstart

**Claude Code**

```bash
git clone <repo-url> && cd cognivise-gtm-os
claude .
# dann z. B.:
# "Fülle den Wissenskern für <firma.de> vor – starte mit knowledge-core/00-company.md"
# "Führe den Skill competitive-radar für die letzten 7 Tage aus"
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
3. **Mensch gibt frei.** Kein Output geht ungeprüft an Vertrieb oder Kunden. Freigabe: Senior PMM.
4. **Kompetenz statt Abhängigkeit.** Das interne Team betreibt das System nach der Übergabe selbst.
5. **DSGVO by design.** Siehe [`docs/governance.md`](docs/governance.md).

## Inspiration

Welche offenen Projekte wir als Vorlage genutzt haben und was uns unterscheidet: [`docs/inspiration.md`](docs/inspiration.md)

---

© Cognivise · Vertraulich, nur für Kundenprojekte
