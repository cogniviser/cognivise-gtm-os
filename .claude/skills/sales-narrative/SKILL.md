---
name: sales-narrative
description: Leitet aus der freigegebenen Kern-Story einen Sales Pitch und ein Sales Deck für B2B-Software ab - Einstieg über den Markt-Insight, Wertthemen mit Belegen, Einwände, Varianten je Persona und Gesprächsleitfaden für Discovery und Demo. Verwenden bei Sales Pitch, Sales Deck, Pitch-Story, Erstgespräch, Demo-Story oder Talk Track.
---

# Sales Narrative

Marketing erzählt, um Aufmerksamkeit zu gewinnen. Vertrieb erzählt, um eine Entscheidung im Buying Center zu ermöglichen. Dieser Skill macht aus der Kern-Story einen Pitch, den Reps im Gespräch führen können – mit Pausen für Fragen und Belegen für Skeptiker.

Voraussetzung: freigegebene Kern-Story aus `strategic-narrative` oder zumindest `02-positioning-messaging.md`.

## Auslöser
- Neues Sales Deck, neuer Pitch nach Repositionierung
- Reps pitchen Features statt Wert, Discovery bleibt oberflächlich
- Neues Segment, neue Persona, neuer Markt (z. B. DACH-Mittelstand vs. Konzern)

## Inputs
- Kern-Story (`outputs/strategic-narrative/` freigegeben oder Abschnitt in 02)
- `01-icp-personas.md` (Buying Center, Auslöser, Einwände)
- `03-competitors/` und aktuelle Battlecards
- `04-proof-library.md`
- Optional: 3–5 aufgezeichnete Erstgespräche (beste und schwächste)

## Schritte
1. **Insight als Einstieg.** Ein Satz über den Markt, den der Käufer bestätigen oder bestreiten kann – keine Vorstellung des Anbieters. Mit Quelle.
2. **Den Default spiegeln.** Wie lösen vergleichbare Unternehmen das heute? Als Frage formulieren, damit der Käufer selbst erzählt.
3. **Kriterien setzen.** Woran sollte man eine gute Lösung messen? Kriterien so wählen, dass sie den Wert aus 02 abbilden – fair, nachvollziehbar, ohne Wettbewerber zu nennen.
4. **Wertthemen.** Höchstens drei, je mit: Problem in Kundensprache, Fähigkeit, Beleg (Proof-ID), Demo-Moment.
5. **Einwände vorwegnehmen.** Die drei häufigsten aus Win/Loss und 01, je mit Antwort und Beleg.
6. **Varianten je Persona.** Pro Rolle im Buying Center: welches Wertthema zuerst, welche Zahl, welches Wort. Ein Pitch, keine fünf Pitches.
7. **Discovery-Fragen.** Pro Baustein 2–3 offene Fragen, die den Käufer seine eigene Geschichte erzählen lassen.
8. **Demo-Story.** Die Demo folgt den Wertthemen, nicht dem Menü. Pro Thema ein „Aha“-Moment in höchstens 3 Minuten.
9. **Abschluss.** Die kleine Wahl aus der Kern-Story als konkreter nächster Schritt mit Datum.

## Qualitätsregeln
- Jede Zahl mit Proof-ID. Keine ungedeckten Prozentversprechen.
- Wettbewerber nicht nennen, außer der Käufer fragt – dann fair nach Battlecard.
- Folien scannbar: eine Aussage pro Folie, Kundensprache, keine Buzzwords.
- „du“ im internen Leitfaden, „Sie“ in kundengerichteten Folien, wenn `00-company.md` das so festlegt.

## Output
`outputs/sales-narrative/JJJJ-MM-TT-<segment>.md`:
- Pitch-Fluss (Insight → Default → Kriterien → Wertthemen → Belege → Einwände → nächster Schritt)
- Folien-Gerüst mit Sprecher-Notizen
- Persona-Matrix, Discovery-Fragen, Demo-Story
- Übungsaufgaben für `rep-onboarding`

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM und Vertriebsleitung. Test: zwei Reps pitchen live, ein Manager bewertet nach Checkliste.

---
Inspiriert von April Dunfords öffentlich beschriebenem Ansatz zum Sales Pitch („Sales Pitch“, Newsletter „Sales-First Storytelling“) und dem Skill `sales-enablement` (coreyhaines31/marketingskills, MIT). Eigene Formulierung. Nicht mit den genannten Personen verbunden.
