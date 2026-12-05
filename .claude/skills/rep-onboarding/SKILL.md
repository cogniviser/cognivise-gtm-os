---
name: rep-onboarding
description: Erstellt einen Onboarding-Plan mit Lernpfad, Pitch-Übungen und Wissenscheck für neue Vertriebs- oder CS-Mitarbeitende aus dem Wissenskern. Verwenden bei Onboarding, Einarbeitung, Ramp-up oder Zertifizierung neuer Reps.
---

# Rep-Onboarding

## Auslöser
Pro neuer Person in Vertrieb oder Customer Success; erneut nach jedem Messaging-Refresh als Auffrischung.

## Inputs
- `knowledge-core/` komplett
- Freigegebene Battlecards und Launch-Kits
- Rolle und Segment der neuen Person

## Schritte
1. Lernpfad für 30 Tage nach Woche: Woche 1 Markt, ICP und Story; Woche 2 Produkt und Belege; Woche 3 Wettbewerb und Einwände; Woche 4 Deal-Praxis.
2. Pro Woche: Lesestoff (Dateien), 1 Übung (z. B. Pitch an CFO aufnehmen), 5 Wissensfragen.
3. Rollenspiel-Szenarien aus echten (pseudonymisierten) Win/Loss-Fällen.
4. Abschlusscheck: Elevator Pitch, 3 Einwände, 1 Wettbewerbsvergleich.

## Qualitätsregeln
- Nur freigegebenes Wissen; aktuelle Versionsnummer des Wissenskerns nennen.
- Übungen an der Rolle und dem Segment der Person ausrichten.

## Output
`outputs/rep-onboarding/JJJJ-MM-TT-<rolle>.md`

```
## Lernpfad (4 Wochen)
## Übungen und Rollenspiele
## Wissenscheck mit Lösungen (separater Abschnitt für Führungskraft)
## Abschlusskriterien
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 1**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Vertriebsleitung und PMM.
