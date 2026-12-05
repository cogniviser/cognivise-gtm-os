---
name: win-loss-analysis
description: Monatliche Win/Loss-Analyse aus CRM-Deals und Call-Transkripten mit belegten Gründen. Verwenden bei Fragen wie "warum verlieren wir Deals", Win/Loss, Verlustgründe, Win-Rate gegen Wettbewerber.
---

# Win/Loss-Analyse

## Auslöser
Monatlich vor dem Win/Loss-Review oder nach Abschluss eines strategischen Deals (gewonnen oder verloren).

## Inputs
- CRM: abgeschlossene Deals im Zeitraum (Stage, Betrag, Segment, Wettbewerber-Feld, Verlustgrund, Notizen)
- Call-Transkripte zu diesen Deals (Discovery, Demo, Verhandlung)
- `knowledge-core/01-icp-personas.md`, `02-positioning-messaging.md`, `03-competitors/`

## Schritte
1. Deals segmentieren: gewonnen / verloren / „No Decision“; nach Wettbewerber und Segment.
2. Für jeden Deal die echten Gründe aus den Transkripten ableiten – das CRM-Feld „Verlustgrund“ ist oft unvollständig.
3. Jeden Grund mit **mindestens einem wörtlichen Zitat** belegen (Deal-ID, Call-Datum).
4. Gründe zu Mustern bündeln: Produkt-Lücke, Preis/Wert, Messaging/Verständnis, Vertriebsprozess, Vertrauen/Referenzen, Timing.
5. Muster mit der Messaging-Architektur abgleichen: Wo kommt eine Säule nicht an? Wo argumentiert der Wettbewerber besser?
6. Je Muster eine Empfehlung mit Owner: PMM, Vertrieb, Produkt oder CS.

## Qualitätsregeln
- Kein Grund ohne Zitat. Zitate kurz und wörtlich.
- Namen von Personen auf Kundenseite pseudonymisieren („CFO, Maschinenbau, 800 MA“).
- Stichprobengröße nennen; bei < 10 Deals als Tendenz kennzeichnen.

## Output
`outputs/win-loss-analysis/JJJJ-MM-win-loss.md`

```
## Auf einen Blick
Zeitraum · Deals gewonnen/verloren/No Decision · Win-Rate gesamt und je Hauptwettbewerber

## Die 3 wichtigsten Muster
1. [Muster] – betroffen: x Deals – Beleg: „…“ (Deal-ID, Datum)
   Empfehlung: … · Owner: …

## Je Wettbewerber
| Wettbewerber | Gewonnen | Verloren | Hauptgrund | Beleg |

## Änderungsvorschläge
- Wissenskern: …
- Battlecards: …
- Produkt: …
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM; Ergebnisse werden im monatlichen Win/Loss-Review mit Vertrieb und Produkt entschieden.
