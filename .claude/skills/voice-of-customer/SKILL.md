---
name: voice-of-customer
description: Monatliche Synthese der Kundenstimme aus Calls, Support-Tickets, NPS und Reviews. Verwenden bei Fragen nach Kundenfeedback, Kundenstimme, VoC, was Kunden an uns schätzen oder kritisieren.
---

# Kundenstimme (Voice of Customer)

## Auslöser
Monatlich oder vor Messaging-Refresh, Launch oder Roadmap-Planung.

## Inputs
- Call-Transkripte mit Bestandskunden (Onboarding, QBR, Renewal)
- Support-Tickets und NPS-Kommentare (Export)
- Öffentliche Reviews (G2, Gartner Peer Insights) der letzten 90 Tage
- `knowledge-core/01-icp-personas.md`, `02-positioning-messaging.md`

## Schritte
1. Aussagen sammeln und nach Thema clustern: Nutzen erlebt, Probleme, Wünsche, Wechselgründe, verwendete Sprache.
2. Für jedes Cluster: Häufigkeit, Segment, typische Formulierung der Kunden (wörtlich).
3. Abgleich mit der Messaging-Architektur: Sagen Kunden dasselbe wie wir? Welche Worte nutzen sie, die wir nicht nutzen?
4. Neue Belegkandidaten für `04-proof-library.md` markieren (mit Hinweis „Freigabe beim Kunden anfragen“).

## Qualitätsregeln
- Wörtliche Zitate mit Quelle; keine Namen auf Kundenseite.
- Lob und Kritik ausgewogen darstellen.

## Output
`outputs/voice-of-customer/JJJJ-MM-voc.md`

```
## Was Kunden an uns schätzen (in ihren Worten)
## Was sie stört
## Wünsche mit Häufigkeit
## Sprache der Kunden vs. unser Messaging
| Kunden sagen | Wir sagen | Empfehlung |
## Belegkandidaten
## Änderungsvorschläge für den Wissenskern
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM; Produkt erhält die Themen „Probleme“ und „Wünsche“.
