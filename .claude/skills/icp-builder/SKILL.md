---
name: icp-builder
description: Erstellt 01-icp-personas.md - Ideal Customer Profile mit Belegen aus CRM-Daten und Kundenforschung, Anti-ICP, Kaufauslöser, Buying Center und Kaufprozess. Verwenden bei ICP, Zielkunden definieren, Buyer Personas, Buying Center, Segmentierung oder "wer ist unser bester Kunde".
---

# ICP und Buying Center

## Inputs
- CRM-Export der letzten 12–24 Monate: gewonnene und verlorene Deals mit Branche, Größe, Region, Quelle, Deal-Größe, Zyklusdauer, Wettbewerber; Bestandskunden mit Umsatz, Expansion, Abwanderung
- Synthese aus `customer-research`
- Vorlage: `knowledge-core/01-icp-personas.md`

## Schritte
1. **Beste Kunden zuerst** – nicht alle Kunden. Kriterien: schnell Wert erreicht, gewachsen (Expansion), geblieben, wenig Support-Aufwand, gute Marge.
2. **Daten auswerten** je Merkmal (Branche, Größe, Region, Tech-Umfeld): Win-Rate, durchschnittliche Deal-Größe, Zyklusdauer, Bindung. Merkmale behalten, die bei den besten Kunden deutlich häufiger sind.
3. **Auslöser** aus der Kundenforschung: Welche Ereignisse gehen einem Kauf voraus (neue Führungskraft, Audit-Befund, Wachstum, Systemwechsel)? Diese Auslöser sind später die Signale für Outbound.
4. **Anti-ICP** festlegen: Wer kauft zwar, wird aber nicht erfolgreich oder wandert ab? Mit Begründung aus Daten.
5. **Buying Center** je Rolle (Nutzer, Champion, Entscheider, Budgetverantwortliche, technische Prüfer, Einkauf/Legal): Ziel, Sorge, was überzeugt, typische Einwände – mit Kundenzitaten.
6. **Kaufprozess** typisch beschreiben inkl. Rolle von Analysten, Peer-Bewertungen und Referenzen; durchschnittliche Dauer aus dem CRM.

## Qualitätsregeln
- Jedes ICP-Merkmal mit Zahl und Quelle (z. B. „Win-Rate 42 % vs. 21 % gesamt, CRM 2025–2026, n = 64“).
- Kleine Stichproben (n < 15 je Segment) als Tendenz kennzeichnen.
- Personas sind Rollen im Kaufprozess, keine fiktiven Lebensläufe.
- Daten mit Personenbezug nur aggregiert ausgeben.

## Output
Entwurf in `outputs/knowledge-core-setup/JJJJ-MM-TT-01-icp.md`:
```
## ICP (mit Belegen)
| Merkmal | Ausprägung | Kennzahl | Quelle |
## Anti-ICP
## Kaufauslöser (Signale)
## Buying Center
## Kaufprozess
## Offene Fragen
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 3**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM mit Vertriebsleitung.

---
Inspiriert von: `ideal-customer-profile` (phuryn/pm-skills, MIT); `icp-builder` (openclaudia/openclaudia-skills, MIT) – Belege statt Annahmen, Annahmen kennzeichnen.
