---
name: company-voice-profile
description: Erstellt 00-company.md - Steckbrief, Geschäftsmodell und GTM-Motion mit Kennzahlen, Strategie (Diagnose, fünf Entscheidungen, Annahmen), Ursprung und Haltung, Werte als Verhalten, Stimme und Ton je Kontext, Ziele, Entscheidungswege und Rahmenbedingungen - aus Website, Daten, echten Texten und einem Interview mit der Geschäftsführung. Verwenden bei Unternehmensprofil, Strategie erfassen, Brand Voice, Tonalität, Styleguide oder als erster Schritt beim Aufbau des Wissenskerns.
---

# Unternehmensprofil, Strategie und Tonalität

`00-company.md` ist die Datei, die jeder Skill zuerst liest. Ist sie oberflächlich, werden alle Outputs generisch. Deshalb drei Quellen mit klarer Zuständigkeit:

| Teil der Vorlage | Quelle | Nie |
|---|---|---|
| 1 Steckbrief, 2 Geschäftsmodell, 10 Systeme | öffentliche Quellen, CRM, Finanzen | schätzen ohne Kennzeichnung |
| 3 Strategie, 4 Ursprung und Haltung, 7 Ziele, 8 Entscheidungen | Interview mit der Geschäftsführung | aus der Website ableiten |
| 6 Stimme und Ton | echte, erfolgreiche Texte | aus Adjektiven im Meeting |

## Inputs
- Website (Start, Produkt, Preise, Über uns, Karriere, Blog), Pitch-, Vertriebs- und Investorendecks, Stellenanzeigen
- CRM-Kennzahlen (Zyklus, Win-Rate, ACV, Quellen), Finanzbänder, Bindungskennzahlen
- Texte, die nachweislich gut funktioniert haben; Texte der Gründer; 2–3 gute Vertriebsgespräche
- Narrativ-Inventar aus `knowledge-core-setup`
- 60–90 Minuten mit der Geschäftsführung (Leitfaden: [references/strategy-interview.md](references/strategy-interview.md))

## Schritte
1. **Fakten sammeln** (Teile 1, 2, 9, 10): jede Angabe mit Quelle und Konfidenz B/I/A. Kategorie so, wie Kunden suchen würden. GTM-Motion mit Zahlen: Anteile der Kanäle und Pipeline-Quellen, ACV und Zyklus je Segment, Land-and-Expand-Muster.
2. **Interview mit der Geschäftsführung vorbereiten**: Fakten, Narrativ-Inventar und Widersprüche vorab zusammenfassen, damit das Gespräch über Entscheidungen geht, nicht über Daten.
3. **Strategie erfassen** (Teil 3):
   - Kern: Diagnose → Leitlinie → abgestimmte Maßnahmen
   - Fünf Entscheidungen: woran wir Gewinnen messen, wo wir spielen (und bewusst nicht), wie wir gewinnen, welche Fähigkeiten, welche Steuerung
   - „Was müsste wahr sein?“: 3–5 Annahmen mit Prüfweg
   - Auf schwache Strategie prüfen: Ziele statt Entscheidungen, Floskeln, fehlender Verzicht → nachfragen
4. **Ursprung und Haltung** (Teil 4): Gründungsgeschichte mit dem Default, gegen den das Unternehmen angetreten ist; Werte nur als beobachtbares Verhalten mit Beispiel aus dem Alltag; was das Unternehmen nicht tut, auch wenn es Umsatz bringt.
5. **Stimme und Ton aus echten Texten** (Teil 6):
   - 3–5 Merkmale „Wir sind / Das heißt konkret / Wir sind nicht“, je mit Originalsatz als Beleg
   - Ton je Kontext (Website, Vertrieb extern und intern, Support, Wettbewerbsvergleich, Analysten, LinkedIn)
   - Ein Vorher/Nachher-Beispiel, Wortliste mit Gründen, Sprachregeln (Gendern, Anglizismen, Zahlen)
   - Schreibregeln nach Zinsser übernehmen und an die Stimme anpassen: [references/zinsser.md](references/zinsser.md)
   - Wenn erfolgreiche Texte das Profil immer wieder auf dieselbe Weise brechen, ist eher das Profil falsch: als offene Frage vorlegen
6. **Ziele und Entscheidungswege** (Teile 7, 8): nur von der Geschäftsführung, mit Ausgangswert, Owner, Messquelle; wer entscheidet über Positionierung, Preise, Roadmap, Budget, Analysten; Owner je Wissenskern-Datei.
7. **Lücken und Widersprüche** in Teil 11 sammeln, mit Owner und Termin.

## Qualitätsregeln
- Keine Strategieaussage ohne Quelle aus der Geschäftsführung oder einem freigegebenen Dokument.
- Werte ohne Verhaltensbeispiel werden gestrichen, nicht geglättet.
- Widersprüche zwischen Quellen (Website duzt, Deck siezt; Website sagt Plattform, Vertrieb sagt Einzelprodukt) offen benennen.
- Spannungsfelder in Teil 8 als Hypothese, nie als Bewertung einzelner Personen.
- Im Wettbewerbskontext: selbstbewusst, fair, belegt.

## Output
Entwurf in `outputs/knowledge-core-setup/JJJJ-MM-TT-00-company.md` nach der Vorlage `knowledge-core/00-company.md` (Teile 1–11), plus Interviewnotizen (intern) und Liste offener Fragen.

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 3**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Geschäftsführung und Senior PMM. Danach Übernahme nach `knowledge-core/00-company.md` (Version 1.0).

---
Inspiriert von: William Zinssers „On Writing Well“ (Schreibregeln); Lafley und Martins öffentlich beschriebener „Strategic Choice Cascade“ („Playing to Win“); Richard Rumelts „Kernel“ aus Diagnose, Leitlinie und abgestimmten Maßnahmen („Good Strategy Bad Strategy“) und dem Skill `good-strategy-bad-strategy` (wondelai/skills, MIT); `brand-voice` / `guideline-generation` (anthropics/knowledge-work-plugins, Apache-2.0) – Wir sind / Wir sind nicht, Stimme vs. Ton; `product-marketing` und Referenz `brand-voice` (coreyhaines31/marketingskills, MIT) – Profil aus Belegen, Vorher/Nachher; `gtm-context` (LeadMagic/gtm-skills, MIT) – GTM-Motion und Kennzahlen im Kontext. Eigene Formulierung. Nicht mit den genannten Personen verbunden.
