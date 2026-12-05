---
name: business-case-narrative
description: Baut mit dem Champion eine Business-Case-Story für CFO, Geschäftsführung oder Vorstand - Kosten des Status quo, Wert mit Spannen aus Belegen, Risiken, Investition und Entscheidungsvorlage. Verwenden bei Business Case, ROI-Story, Entscheidungsvorlage, CFO-Pitch, Budgetfreigabe oder "wie überzeuge ich die Geschäftsführung".
---

# Business-Case-Story

Viele B2B-Deals sterben nicht am Wettbewerber, sondern am Status quo: Der Champion ist überzeugt, aber die Entscheidung oben fällt nicht. Dieser Skill gibt dem Champion eine Story, die er ohne den Anbieter im Raum erzählen kann.

## Auslöser
- Deal in später Phase, Budgetfreigabe steht an
- Champion fragt nach „Unterlagen für die Geschäftsführung“
- `deal-coach` erkennt Risiko „keine Entscheidung“

## Inputs
- CRM-Deal, Discovery-Notizen, Calls (Zahlen des Kunden mit Datum)
- `04-proof-library.md` (Ergebnisse vergleichbarer Kunden)
- `01-icp-personas.md` (Prioritäten von CFO, GF, IT)
- Preis und Konditionen aus dem Angebot

## Schritte
1. **Entscheider verstehen.** Welche Ziele, welche KPIs, welche Risiken zählen für die Person, die unterschreibt?
2. **Kosten des Default.** Was kostet es, nichts zu ändern? Nur mit Zahlen des Kunden; fehlende Werte als `[OFFEN: …]` mit Frage an den Champion.
3. **Wert in Spannen.** Konservativ / erwartbar, mit Annahmen und Belegen vergleichbarer Kunden aus 04. Keine Punktprognosen.
4. **Risiken und Gegenmaßnahmen.** Einführung, Akzeptanz, Integration, Datenschutz – ehrlich und mit Plan.
5. **Investition und Amortisation.** Lizenz, Einführung, interne Zeit. Amortisation als Spanne.
6. **Story auf einer Seite.** Ausgangslage → Default und seine Kosten → Wahl → erwartetes Ergebnis → Risiken → Empfehlung und Entscheidung.
7. **Champion vorbereiten.** Drei Fragen, die der CFO stellen wird, mit Antworten.

## Qualitätsregeln
- Nur Kundenzahlen oder freigegebene Belege. Annahmen sichtbar kennzeichnen.
- Spannen statt Versprechen. Keine Garantien.
- Sprache des Entscheiders: Ergebnis, Risiko, Zeit – keine Features.
- Der Champion ist der Erzähler. Der Anbieter tritt in den Hintergrund.

## Output
`outputs/business-case-narrative/JJJJ-MM-TT-<account>.md`: Einseiter, Rechenblatt-Struktur mit Annahmen, Q&A für den Champion. Intern; Weitergabe an den Kunden erst nach Freigabe.

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 1 (mit Zahlen aus 04 außerhalb der Freigabe: Stufe 2)**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Account Owner und Senior PMM; Preisangaben durch die Vertriebsleitung.

---
Inspiriert von den Skills `account-plan` und `deal-advance-gap` (anthropics/knowledge-work-plugins, Apache-2.0) sowie den ROI-Abschnitten in `sales-enablement` (coreyhaines31/marketingskills, MIT). Eigene Formulierung.
