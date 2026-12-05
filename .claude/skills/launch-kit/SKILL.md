---
name: launch-kit
description: Erstellt aus Release-Notes und Wissenskern ein Launch-Kit (Tiering, Botschaft, Pitch, FAQ, Enablement, Kanalplan). Verwenden bei Produktlaunch, Feature-Launch, Release-Kommunikation oder Launch-Planung.
---

# Launch-Kit

## Auslöser
Pro Release, spätestens 3 Wochen vor dem Termin (Tier 1) bzw. 1 Woche (Tier 2/3).

## Inputs
- Release-Notes / Produktspezifikation
- `05-product-roadmap.md`, `02-positioning-messaging.md`, `01-icp-personas.md`, `04-proof-library.md`
- Relevante Wettbewerberprofile

## Schritte
1. **Tier bestimmen**: 1 = neue Kategorie oder großes Produkt; 2 = wichtige Funktion für ein Segment; 3 = Verbesserung. Begründen.
2. Botschaft ableiten: Welches Problem, für wen, welcher Nutzen, welche Säule wird gestärkt?
3. Assets je nach Tier erstellen (siehe Output).
4. Vertriebsrelevanz: Welche offenen Deals profitieren? Welche Einwände entfallen?
5. Mit `messaging-check` gegenprüfen.

## Qualitätsregeln
- Keine Funktion versprechen, die nicht im Release ist.
- Nutzen vor Funktion; Kundensprache aus `voice-of-customer` nutzen.

## Output
`outputs/launch-kit/JJJJ-MM-TT-<release>.md`

```
## Tier und Begründung
## Botschaft in einem Satz · Säule
## Für den Vertrieb: Pitch in 3 Sätzen, betroffene Deals, Einwände
## Für CS: Was Bestandskunden wissen müssen
## Für Marketing: Kanalplan (Tier 1: Website, PR, Kampagne, Webinar; Tier 2: Blog, E-Mail; Tier 3: Release-Notes)
## FAQ (intern / extern)
## Erfolgsmessung
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM und Produktverantwortliche.
