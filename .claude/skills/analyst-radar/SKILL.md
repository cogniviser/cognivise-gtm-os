---
name: analyst-radar
description: Analysten-Radar und Briefing-Vorbereitung für Gartner, Forrester, IDC, ISG oder BARC. Verwenden bei Fragen zu Magic Quadrant, Wave, Market Guide, Analystenbriefing, Gartner-Kalender oder Analyst Relations.
---

# Analysten-Radar

## Auslöser
Monatlich; zusätzlich 9, 6 und 3 Monate vor einem relevanten Report-Termin; auf Anfrage vor einem Briefing.

## Modus Erstaufbau (für `knowledge-core-setup`)
Wenn `06-analyst-landscape.md` noch leer ist: relevante Reports über Marktkategorie und Wettbewerber finden (Pressemitteilungen „named in …“, Gartner-Kalender, Forrester-Wave-Liste), Analysten-Autoren je Report erfassen, eigene Peer-Insights-Präsenz prüfen und Referenzkunden aus `04-proof-library.md` vorschlagen. Ergebnis als Entwurf von `06` in `outputs/knowledge-core-setup/`.

## Inputs
- `knowledge-core/06-analyst-landscape.md`
- Öffentlicher Gartner-Kalender für Magic Quadrants und Critical Capabilities (gartner.com/en/research/magic-quadrant)
- Öffentliche Report-Ankündigungen und Pressemitteilungen von Wettbewerbern zu Platzierungen
- `02-positioning-messaging.md`, `04-proof-library.md`, `06` Referenzkunden

## Schritte
1. Termine prüfen: Welche relevanten Reports stehen in den nächsten 12 Monaten an? Änderungen gegenüber dem Vormonat?
2. Wettbewerber-Platzierungen und deren Kommunikation sammeln (mit Quelle).
3. Bereitschaft bewerten: Storyline in Marktsprache, Belege, Referenzkunden, Peer-Insights-Bewertungen, letzte Briefings.
4. Bei Briefing-Anfrage: Storyline für 45 Minuten nach der Struktur Markt-Einordnung → Marktsicht → Käufer → Differenzierung mit Beleg → Vision → Traktion; Zeit für Rückfragen einplanen.

## Qualitätsregeln
- Niemals Einfluss auf Bewertungen versprechen oder andeuten.
- Termine immer mit Quelle und Abrufdatum; Kalender ändern sich.
- Briefings sind einseitig: keine Fragen nach Feedback an die Analysten einplanen.

## Output
`outputs/analyst-radar/JJJJ-MM-analysten.md`

```
## Termine (nächste 12 Monate)
| Report | Termin | Quelle/Abruf | Status | Nächster Schritt |
## Bereitschaft (Ampel)
Storyline · Belege · Referenzen · Peer Insights · Briefings
## Wettbewerber-Platzierungen
## Empfehlungen für die nächsten 30 Tage
## Änderungsvorschläge für 06-analyst-landscape.md
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2 (Briefing-Unterlagen: Stufe 3)**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM; Briefing-Unterlagen zusätzlich durch Geschäftsführung.
