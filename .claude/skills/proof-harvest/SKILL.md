---
name: proof-harvest
description: Sammelt und pflegt Belege für 04-proof-library.md - Kennzahlen, Zitate, Referenzen, Zertifikate, Analystenerwähnungen - mit Freigabestatus und Ablaufdatum, inkl. Anfrage zur Freigabe beim Kunden. Verwenden bei Proof Points, Referenzen, Case Studies, Kundenzitaten, Belegen für Claims.
---

# Belege sammeln

## Inputs
- Case Studies, Kundenlogos und Testimonials auf der Website
- Öffentliche Reviews, Analystenerwähnungen, Zertifikate
- Synthese aus `customer-research` (Belegkandidaten), CRM (Referenzbereitschaft), CS (Erfolgszahlen)
- Vorlage: `knowledge-core/04-proof-library.md`

## Schritte
1. **Kandidaten sammeln** und typisieren: Kennzahl, Zitat, Referenz, Logo, Analyst, Zertifikat.
2. **Zuordnen**: Jeder Beleg stützt mindestens eine Messaging-Säule und eine Persona; Lücken je Säule sichtbar machen.
3. **Status setzen**:
   - `freigegeben` – schriftliche Zustimmung des Kunden oder öffentlich vom Kunden selbst
   - `intern` – nur für interne Nutzung und Analystenbriefings unter Vertraulichkeit
   - `angefragt` – Freigabe läuft
4. **Ablaufdatum** setzen (Standard: 24 Monate; Kennzahlen 12 Monate).
5. **Freigabe-Anfrage** für wichtige Kandidaten entwerfen (siehe unten).

## Vorlage Freigabe-Anfrage (kurz, an den Kundenkontakt)
> Betreff: Kurze Freigabe für ein Zitat
> Im Gespräch am [Datum] haben Sie gesagt: „[Zitat]“. Dürfen wir das mit [Name/Rolle, Firma | anonym: Branche, Größe] auf unserer Website und in Präsentationen verwenden? Gern passen wir die Formulierung an.

## Qualitätsregeln
- Kennzahlen nur mit Basis und Zeitraum („Durchlaufzeit −30 % über 6 Monate, 1 Kunde“), keine Hochrechnungen.
- Keine Namen ohne Freigabe.
- Abgelaufene Belege markieren, nicht löschen.

## Output
Entwurf in `outputs/knowledge-core-setup/JJJJ-MM-TT-04-proof.md`:
```
| ID | Typ | Aussage | Kunde | Säule | Quelle | Status | Gültig bis |
## Lücken je Säule
## Offene Freigabe-Anfragen
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 3**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM; Kundenfreigaben dokumentiert ablegen.
