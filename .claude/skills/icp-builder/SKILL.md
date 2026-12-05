---
name: icp-builder
description: Erstellt 01-icp-personas.md - ICP aus den besten Kunden mit CRM-Belegen, Situation und Auslösern, getrennte Werte für Passung und Kaufbereitschaft, Anti-ICP, Brückenkopf-Segment, fünf Einsichten zur Kaufentscheidung, Kaufaufgaben, Wechselkräfte und qualitative Personas aus Käuferinterviews. Verwenden bei ICP, Zielkunden definieren, Buyer Personas, Buying Center, Segmentierung, ICP-Scoring oder "wer ist unser bester Kunde".
---

# ICP, Kaufentscheidung und Buying Center

Zwei Fragen, zwei Datenquellen:
- **Wer passt am besten?** → aus CRM-Daten der besten Kunden (Teil A der Vorlage)
- **Wie und warum kaufen sie?** → aus Interviews mit echten Käufern (Teil B und C)

Ein ICP nur aus Daten bleibt flach, Personas nur aus Workshops sind erfunden. Beides zusammen ergibt die Vorlage `knowledge-core/01-icp-personas.md`.

## Inputs
- CRM-Export 12–24 Monate: gewonnene, verlorene, „keine Entscheidung“ und abgewanderte Deals mit Branche, Größe, Region, Quelle, Deal-Größe, Zyklusdauer, Wettbewerber, Verlustgrund; Bestandskunden mit Umsatz, Ausbau, Kündigung, Supportaufwand
- Synthese aus `customer-research` und mindestens 6–10 Käuferinterviews (Leitfaden: [references/buyer-interview.md](references/buyer-interview.md))
- Win/Loss-Ergebnisse, Call-Transkripte, Signale aus Outbound-Tests
- `00-company.md` (Strategie: wo wir spielen und wo bewusst nicht)

## Schritte

### Teil A · Wer passt
1. **„Beste Kunden“ definieren**, bevor Daten ausgewertet werden: schneller Abschluss, schneller erster Nutzen, Ausbau, keine Kündigung, referenzbereit, normaler Supportaufwand. Nicht nur nach Umsatz.
2. **Die zehn Besten benennen.** Vertrieb, CS und Marketing nennen je 5–10 Kunden; Schnittmenge mit den Kennzahlen abgleichen. Pro Kunde: warum, Auslöser, Gemeinsamkeiten.
3. **Merkmale testen.** 20–40 Kandidaten (Branche, Größe, Systeme, Reifegrad, Organisationsform, Eigentümer, Wachstum) gegen Win-Rate, Zyklus, Bindung vergleichen. Behalten, was die Besten deutlich unterscheidet. Ziel: **3–5 beobachtbare Muss-Merkmale**.
4. **Situation beschreiben**, nicht nur Firmografie: In welcher Lage ist ein Unternehmen, wenn wir besonders wertvoll sind?
5. **Auslöser und Signale.** Was ging den Käufen voraus? Für jeden Auslöser: wie man ihn von außen sieht, mit welchem Tool, in welchem Zeitfenster.
6. **Passung und Kaufbereitschaft getrennt bewerten**, Ausschlussregeln festlegen, Matrix Aktivieren / Pflegen / Beobachten / Aussortieren, Tiers mit Schwellen.
7. **Anti-ICP mit Alternative.** Wer kauft, wird aber nicht erfolgreich? Beleg aus Daten und eine Empfehlung, was diese Interessenten stattdessen tun sollen.
8. **Brückenkopf wählen.** Das engste Segment, in dem wir mit Referenzen untereinander dominieren können – abgestimmt mit „wo wir spielen“ in 00.

### Teil B · Wie gekauft wird
9. **Die Kaufentscheidung konkret formulieren**, die wir beeinflussen wollen.
10. **Fünf Einsichten** aus den Interviews verdichten: auslösende Priorität, Erfolgsfaktoren, wahrgenommene Hürden, Entscheidungskriterien, Kaufweg. Jede mit wörtlichen Belegen.
11. **Kaufaufgaben** zuordnen: Problem erkennen, Lösungen erkunden, Anforderungen festlegen, Anbieter auswählen, absichern, Konsens herstellen. Pro Aufgabe: Beteiligte, Quellen, unser Asset, Lücke.
12. **Wechselkräfte und Default** aus `customer-research` übernehmen oder ergänzen.
13. **DACH-Formalien** erfassen: IT-Sicherheitsfragebogen, AVV, Betriebsrat, Einkauf, Ausschreibungsgrenzen, Budgetzyklus.

### Teil C · Wer im Buying Center was braucht
14. **Rollen mit unterschiedlicher Kaufeinsicht** bestimmen (meist 3–5). Zwei Rollen mit gleichen Einsichten sind eine Persona.
15. **Persona-Profil** je Rolle nach Vorlage: Auslöser, Erfolg, Hürden, Kriterien, Rolle im Kaufweg, Skepsis-Profil, Champion-Eignung, Quellen, Sprachbank, Einwände, Bedarf je Kaufaufgabe, eine Szene aus dem Alltag.
16. **Mit dem Vertrieb prüfen**: 45 Minuten, drei Reps. Frage: „Erkennt ihr eure letzten fünf Deals wieder? Was fehlt?“

## Modus „Laufend nachschärfen“
Bei neuen Call-Transkripten, Win/Loss-Ergebnissen oder Kampagnenzahlen:
1. Signale extrahieren: ICP-Merkmale, Auslöser, Kriterien, Einwände, Kundensprache
2. Mit 01 abgleichen: bestätigt, widerspricht, neu
3. Hypothesen-Tabelle in Teil D aktualisieren (im Test / bestätigt / verworfen)
4. Als „Änderungsvorschläge für den Wissenskern“ ausgeben – nie direkt in 01 schreiben

## Qualitätsregeln
- Jedes ICP-Merkmal mit Kennzahl, n und Quelle („Win-Rate 42 % vs. 21 % gesamt, CRM 2025–2026, n = 64“).
- Konfidenz je Aussage: B (Daten oder ≥ 5 Interviews), I (2–4 Interviews, kleine Stichprobe), A (Annahme). n < 15 je Segment ist höchstens I.
- **Personas ohne Interviews sind Annahmen** und werden so markiert, nicht als fertig ausgegeben.
- Keine fiktiven Namen, Fotos, Hobbys. Rollen und Einsichten statt Lebensläufe.
- Kundensprache wörtlich, kurz, ohne Personennamen. Personenbezogene Daten nur aggregiert.
- Ausschlussregeln und Anti-ICP fair formulieren: Sie sind eine Empfehlung, keine Abwertung.

## Output
Entwurf in `outputs/knowledge-core-setup/JJJJ-MM-TT-01-icp.md` nach der Vorlage `knowledge-core/01-icp-personas.md` (Teile A–D), plus:
- Merkmalsanalyse (Tabelle aller getesteten Merkmale mit Kennzahlen)
- Liste der Annahmen mit Plan zur Prüfung (wen interviewen, welche Daten fehlen)

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 3**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM mit Vertriebsleitung; Personas zusätzlich mit zwei Reps geprüft.

---
Inspiriert von: Adele Revellas öffentlich beschriebenen „5 Rings of Buying Insight“ (Buyer Persona Institute; Begriff ist eine Marke des Instituts); Gartners öffentlich beschriebenen sechs Buying Jobs; April Dunfords Ansatz „beste Kunden sind die, denen unser besonderer Wert am meisten bedeutet“; Geoffrey Moores Brückenkopf-Segment („Crossing the Chasm“). Skills: `ideal-customer-profile` (phuryn/pm-skills, MIT); `icp-builder` (openclaudia/openclaudia-skills, MIT); `icp-scoring` und `icp-targeting-tiers` (LeadMagic/gtm-skills, MIT) – Ausschlussregeln, Sprachbank, Champion-Merkmale; Idee „Passung und Kaufbereitschaft getrennt“ aus `positioning-icp` (chadboyda/agent-gtm-skills) und Rückfluss aus Calls und Kampagnen aus `context-building` (extruct-ai/gtm-skills) – beide ohne angegebene Lizenz, daher nur als Ideenquelle, kein Text übernommen. Nicht mit den genannten Personen oder Organisationen verbunden.
