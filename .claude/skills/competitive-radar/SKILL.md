---
name: competitive-radar
description: Wöchentlicher Wettbewerbs-Radar für B2B-Software. Verwenden, wenn nach Wettbewerber-Bewegungen, Competitive Intelligence, Wettbewerbs-Update oder dem wöchentlichen GTM-Radar gefragt wird.
---

# Wettbewerbs-Radar

## Auslöser
Wöchentlich (vor dem GTM-Radar-Termin) oder auf Anfrage für einen bestimmten Wettbewerber.

## Inputs
- `knowledge-core/03-competitors/*.md` (Liste der Wettbewerber und bekannte Signale)
- `knowledge-core/02-positioning-messaging.md` (unsere Säulen)
- Öffentliche Quellen der letzten 7 Tage: Website und Preisseite, Release-Notes und Blog, Pressemitteilungen, Stellenanzeigen, Bewertungen (G2, Gartner Peer Insights), LinkedIn-Unternehmensseite
- Optional: CRM-Erwähnungen des Wettbewerbers in offenen Deals

## Schritte
1. Für jeden Wettbewerber: Änderungen der letzten 7 Tage sammeln. Nur Fundstellen mit URL und Datum.
2. Jedes Signal einordnen: **Produkt**, **Preis/Packaging**, **Messaging**, **Personal/Expansion**, **Kunden/Partner**, **Analysten**.
3. Relevanz bewerten (hoch/mittel/niedrig): Berührt es eine unserer Messaging-Säulen, unser ICP oder laufende Deals?
4. Für jedes Signal mit hoher Relevanz: Was bedeutet es für uns, und was ist die empfohlene Reaktion (Battlecard, Messaging, Produkt, keine)?
5. Bestehende Signale in den Wettbewerberprofilen nicht doppelt melden.

## Qualitätsregeln
- Keine Spekulation als Fakt; Vermutungen als „Hypothese“ markieren.
- Wettbewerber fair beschreiben; Stärken nicht kleinreden.
- Maximal 5 Top-Signale insgesamt; der Rest in die Anlage.

## Output
`outputs/competitive-radar/JJJJ-MM-TT-radar.md`

```
## Top-Signale der Woche
1. [Wettbewerber] – [Signal] – Relevanz: hoch – Quelle: [URL, Datum]
   Bedeutung für uns: …
   Empfehlung: [Battlecard-Update / Messaging prüfen / an Produkt / keine]

## Anlage: alle Signale
| Wettbewerber | Kategorie | Signal | Quelle | Relevanz |

## Änderungsvorschläge für den Wissenskern
- 03-competitors/[name].md → Abschnitt „Signale“: …
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM vor dem Radar-Termin. Battlecard-Updates werden mit `battlecard-update` umgesetzt.
