---
name: persona-message-test
description: Testet Botschaften, Headlines oder Kampagnentexte gegen die Personas aus dem Buying Center und simuliert deren Reaktion als Vorab-Test. Verwenden bei Messaging-Test, A/B-Vorauswahl von Headlines oder "wie wirkt das auf CFO/IT/Champion".
---

# Persona-Message-Test

## Auslöser
Vor Kampagnen, Launches oder Website-Änderungen, wenn mehrere Varianten zur Auswahl stehen.

## Inputs
- 2–5 Varianten der Botschaft
- `01-icp-personas.md` (Ziele, Sorgen, Einwände je Rolle)
- `voice-of-customer`-Outputs (echte Kundensprache)

## Schritte
1. Für jede relevante Persona die Variante aus deren Sicht lesen: Verstehe ich in 5 Sekunden, was es ist? Ist es für mich relevant? Glaube ich es? Was fehlt?
2. Je Variante und Persona Klarheit, Relevanz und Glaubwürdigkeit (1–5) mit kurzer Begründung bewerten.
3. Stärkste Variante je Persona und gesamt benennen; eine verbesserte Variante vorschlagen.

## Qualitätsregeln
- **Simulation ersetzt keinen echten Test.** Ergebnis immer als Vorauswahl kennzeichnen und einen echten Test empfehlen (Kundeninterviews, A/B-Test, Message-Testing-Panel).
- Bewertungen an konkreten Persona-Merkmalen festmachen, nicht an Geschmack.

## Output
`outputs/persona-message-test/JJJJ-MM-TT-<thema>.md`

```
| Variante | Persona | Klarheit | Relevanz | Glaubwürdigkeit | Begründung |
## Empfehlung
## Verbesserte Variante
## Vorschlag für den echten Test
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 0**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

PMM entscheidet, welche Varianten in den echten Test gehen.
