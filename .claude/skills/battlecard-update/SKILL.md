---
name: battlecard-update
description: Erstellt oder aktualisiert eine Battlecard gegen einen Wettbewerber auf Basis von Wettbewerberprofil, Radar und Win/Loss. Verwenden bei Battlecard, Wettbewerbsvergleich für den Vertrieb oder "wie gewinnen wir gegen X".
---

# Battlecard-Update

## Auslöser
Nach einem Radar-Signal mit hoher Relevanz, nach dem monatlichen Win/Loss-Review oder auf Anfrage.

## Inputs
- `knowledge-core/03-competitors/<name>.md`
- Neueste Outputs aus `outputs/competitive-radar/` und `outputs/win-loss-analysis/`
- `02-positioning-messaging.md`, `04-proof-library.md`
- Bisherige Battlecard (falls vorhanden)

## Schritte
1. Was hat sich seit der letzten Version geändert? Nur diese Teile anpassen.
2. Battlecard in fester Struktur aufbauen (siehe Output), maximal 1 Seite.
3. „Wie wir gewinnen“ ausschließlich aus Win/Loss-Belegen ableiten.
4. Einwände des Wettbewerbers mit kurzer, belegter Antwort; Gegenfragen für Discovery ergänzen.
5. Fallen markieren: Aussagen, die der Vertrieb **nicht** machen soll (nicht belegbar, rechtlich heikel).

## Qualitätsregeln
- Fair und faktenbasiert, keine Abwertung.
- Jede Behauptung über den Wettbewerber mit Quelle und Datum.
- In 2 Minuten lesbar.

## Output
`outputs/battlecard-update/JJJJ-MM-TT-<wettbewerber>.md`

```
# Battlecard: [Wir] vs. [Wettbewerber] · Stand [Datum] · Version [n]
## In 30 Sekunden
## Wann wir gewinnen (Belege)
## Wann wir verlieren (ehrlich)
## Ihre Stärken – und wie wir damit umgehen
## Einwände und Antworten
| Sie sagen | Wir sagen | Beleg |
## Discovery-Fragen, die unsere Stärken sichtbar machen
## Nicht sagen
## Änderungen gegenüber der letzten Version
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM, danach Verteilung über das Enablement-Tool oder CRM.
