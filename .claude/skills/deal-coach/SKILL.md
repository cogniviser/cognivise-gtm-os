---
name: deal-coach
description: Bereitet einen konkreten Deal vor oder nach - Story für das Buying Center, Einwände, Wettbewerber, nächste Schritte - auf Basis von CRM, Calls und Wissenskern. Verwenden bei Dealvorbereitung, Einwandbehandlung oder "wie gewinnen wir Account X".
---

# Deal-Coach

## Auslöser
Auf Anfrage eines Vertriebsmitarbeitenden vor einem wichtigen Termin oder nach einem Call.

## Inputs
- Deal im CRM (Stage, Betrag, Kontakte und Rollen, Wettbewerber, Notizen)
- Transkripte der bisherigen Calls
- `01-icp-personas.md`, `02-positioning-messaging.md`, `03-competitors/`, `04-proof-library.md`, aktuelle Battlecard

## Schritte
1. Deal-Lage zusammenfassen: Auslöser, Schmerz in Worten des Kunden, Entscheidungsprozess, Buying Center, Risiken.
2. Je Rolle im Buying Center: Was ist ihr wichtigstes Ziel, welche Säule und welcher Beleg passen?
3. Gefallene und erwartbare Einwände mit Antwort und Beleg.
4. Wettbewerbssituation mit Verweis auf die Battlecard.
5. Nächste Schritte und 3 Discovery-Fragen für den nächsten Termin.

## Qualitätsregeln
- Nur Belege mit Status „freigegeben“ für kundengerichtete Aussagen.
- Keine Roadmap-Versprechen, die laut `05-product-roadmap.md` nicht genannt werden dürfen.
- Lücken im Deal (fehlender Economic Buyer, unklarer Prozess) klar benennen.

## Output
`outputs/deal-coach/JJJJ-MM-TT-<account>.md` (nur intern)

```
## Lage in 5 Sätzen
## Buying Center
| Rolle | Ziel | Säule | Beleg | Status im Deal |
## Einwände und Antworten
## Wettbewerb
## Risiken und Lücken
## Nächste Schritte und Discovery-Fragen
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 0**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Keine formale Freigabe (intern, deal-spezifisch); Vertriebsleitung kann stichprobenartig prüfen.
