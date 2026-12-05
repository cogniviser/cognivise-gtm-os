# Zielkunden (ICP), Kaufentscheidung und Buying Center

Version: 0.2 (Vorlage) · Owner: [Senior PMM] · Mitverantwortlich: [Vertriebsleitung] · Letzte Freigabe: [Datum] · Nächster Review: [Datum]

> **Grundsatz:** Der ICP beschreibt Unternehmen, die sich am meisten für unseren besonderen Wert interessieren – nicht alle, die kaufen könnten. Personas beschreiben, **wie und warum** Menschen kaufen, nicht wie sie aussehen. Quellen: CRM-Daten (`icp-builder`), Käuferinterviews (`customer-research`, Leitfaden in `.claude/skills/icp-builder/references/buyer-interview.md`). Konfidenz je Aussage: **B** = belegt (Daten oder ≥ 5 Interviews), **I** = Indiz (2–4 Interviews oder kleine Stichprobe), **A** = Annahme.

---

## Teil A · Ideal Customer Profile (Unternehmen)

### A1. Datenbasis und Definition „beste Kunden“

| Feld | Inhalt |
|---|---|
| Zeitraum und Quelle | [CRM, 01/2025–12/2026] |
| Stichprobe | [n gewonnen · n verloren · n „keine Entscheidung“ · n abgewandert] |
| Interviews | [Anzahl, davon gewonnen / verloren / Status quo geblieben] |
| Woran wir „beste Kunden“ messen | [z. B. schneller Abschluss, Zeit bis zum ersten Nutzen, NRR > 110 %, keine Abwanderung, referenzbereit, normaler Supportaufwand] |

**Die zehn besten Kunden** (pseudonymisiert, Gründe aus Daten):
| # | Kunde (Branche, Größe) | Warum „beste“ | Auslöser für den Kauf | Was sie gemeinsam haben |
|---|---|---|---|---|
| 1 | [ ] | [ ] | [ ] | [ ] |

### A2. Der ICP in zwei Sätzen
> [Unternehmen der Art …, die sich gerade in der Situation … befinden und … brauchen. Für sie zählt besonders …, weil …]

Situation schlägt Firmografie: Beschreibt, **in welcher Lage** ein Unternehmen ist, nicht nur Branche und Größe.

### A3. Merkmale

| Kategorie | Merkmal | Ausprägung | Beobachtbar über (Signal, Datenquelle) | Beleg (Kennzahl, n, Quelle) | Konf. | Gewicht |
|---|---|---|---|---|---|---|
| Firmografie | Branche | [ ] | [WZ-Code, Website] | [Win-Rate 42 % vs. 21 % gesamt, n = 64] | | Muss / Soll |
| Firmografie | Größe | [Mitarbeitende, Umsatz] | [Handelsregister, LinkedIn] | | | |
| Firmografie | Region, Sprache | [ ] | | | | |
| Technografie | Systeme im Umfeld | [z. B. SAP S/4, Microsoft 365, DATEV] | [Stellenanzeigen, BuiltWith] | | | |
| Situation | Reifegrad im Problem | [z. B. Excel-basiert, erste Insellösung, Ablösung Altsystem] | [Calls, Stellenanzeigen] | | | |
| Organisation | Wer besitzt das Problem | [z. B. eigene Rolle „Head of …“ vorhanden] | [LinkedIn] | | | |
| Organisation | Kaufstil | [Inhaber entscheidet / Gremium / Konzern-Einkauf] | | | | |
| Verhalten | Veränderungsbereitschaft | [z. B. hat in den letzten 2 Jahren ein Kernsystem eingeführt] | | | | |
| Budget | Budgetrealität | [Budget vorhanden ab …, Budgetzyklus] | | | | |

### A4. Auslöser (warum jetzt)

| Auslöser | Warum er einen Kauf auslöst | Beobachtbares Signal | Quelle des Signals | Anteil in gewonnenen Deals | Zeitfenster |
|---|---|---|---|---|---|
| [Neue Führungskraft im Bereich] | [will in 100 Tagen Wirkung zeigen] | [Personalmeldung, LinkedIn] | [Apify, Sales Navigator] | [ ] | [3–9 Monate] |
| [Audit-Befund, neue Regulierung] | | | | | |
| [Wachstum, Übernahme, Standort] | | | | | |
| [Ablösung Altsystem, Vertragsende] | | | | | |

### A5. Passung und Kaufbereitschaft getrennt bewerten

Zwei getrennte Werte, damit sichtbar bleibt, ob ein Account gut passt, aber noch nicht sucht – oder schlecht passt, aber gerade aktiv sucht.

| Wert | Bestandteile (Gewicht) | Datenquelle |
|---|---|---|
| **Passung (0–100)** | [Firmografie 40 · Technografie 30 · Situation/Reifegrad 30 – Gewichte aus A3-Belegen ableiten] | CRM, Firmendaten |
| **Kaufbereitschaft (0–100)** | [Auslöser aus A4 40 · eigene Signale (Website, Webinar, Antworten) 40 · Drittanbieter-Signale 20] | Signal-Tools, Website |

| | Kaufbereitschaft hoch | Kaufbereitschaft niedrig |
|---|---|---|
| **Passung hoch** | **Aktivieren**: Tier 1, persönliche Ansprache binnen [x] Tagen | **Pflegen**: Tier 2, Inhalte und Signale beobachten |
| **Passung niedrig** | **Beobachten**: kein Outbound; häufen sich Abschlüsse hier, ICP prüfen | **Aussortieren**: keine Ressourcen |

**Ausschlussregeln** (setzen die Passung auf 0, egal wie andere Merkmale aussehen): [z. B. Branche X, unter Mindest-Auftragswert, langfristiger Vertrag mit Anbieter Y bis …]

| Tier | Definition | Anzahl im Markt (DACH) | Vorgehen |
|---|---|---|---|
| 1 · Kern | Passung ≥ [70] und Kaufbereitschaft ≥ [50] | [ ] | 1:1 ABM, persönliche Ansprache |
| 2 · Passend | Passung ≥ [70], Kaufbereitschaft niedrig | [ ] | 1:wenige, Signale beobachten |
| 3 · Randbereich | Passung [40–69] | [ ] | nur Inbound, kein Outbound |

**Kalibrierung:** Einmal pro Quartal die Werte der letzten gewonnenen und verlorenen Deals nachrechnen. Liegen viele Gewinne unter der Schwelle, sind Gewichte oder Merkmale falsch.

### A6. Anti-ICP (respektvolle Absage)

| Merkmal | Warum kein Fit | Beleg (Abwanderung, Verlust, Aufwand) | Was wir stattdessen empfehlen |
|---|---|---|---|
| [< 50 Mitarbeitende] | [Einführungsaufwand > Nutzen] | [Churn 38 % vs. 9 %, n = 21] | [Partnerlösung X / später wiederkommen] |

### A7. Brückenkopf und Segmente

**Brückenkopf-Segment** (das engste Segment, das wir dominieren können, bevor wir ausweiten): [ ] – Begründung: [Referenzen untereinander, gleiche Sprache, erreichbar über dieselben Kanäle]

Segmente (nur wenn sich das Kaufverhalten unterscheidet):

| Segment | Unterschied im Kauf | Unterschied im Wert | Priorität | Eigene Persona-Variante nötig? |
|---|---|---|---|---|
| [ ] | | | | |

---

## Teil B · Die Kaufentscheidung

### B1. Die Entscheidung, die wir beeinflussen wollen
> [Konkret: z. B. „Ein Mittelständler entscheidet, seine Planung von Excel auf eine Planungssoftware umzustellen, und wählt einen Anbieter.“]

### B2. Fünf Einsichten zur Kaufentscheidung (Buying Center gesamt)

| Einsicht | Was wir wissen | Wörtliche Belege (kurz, Quelle) | Konf. |
|---|---|---|---|
| **Auslösende Priorität** – was im Unternehmen passiert, dass jetzt investiert wird | [ ] | [„…“ – Interview 2026-10-12, Branche X] | |
| **Erfolgsfaktoren** – welches Ergebnis Käufer erwarten | [ ] | | |
| **Wahrgenommene Hürden** – was sie an uns oder an der Lösungsart zweifeln lässt | [ ] | | |
| **Entscheidungskriterien** – woran sie Optionen vergleichen, in ihren Worten | [ ] | | |
| **Kaufweg** – wer wann beteiligt ist, welche Quellen sie nutzen | [ ] | | |

### B3. Kaufaufgaben (Buying Jobs) und unsere Unterstützung

Käufer erledigen diese Aufgaben nicht der Reihe nach, sondern springen zwischen ihnen hin und her.

| Kaufaufgabe | Was Käufer hier klären | Wer beteiligt ist | Quellen, denen sie trauen | Was wir bereitstellen | Lücke |
|---|---|---|---|---|---|
| Problem erkennen | [Ist das Problem groß genug?] | | [Peers, Analysten, Fachmedien] | [Benchmark, Check] | |
| Lösungen erkunden | [Welche Lösungsarten gibt es?] | | | | |
| Anforderungen festlegen | [Was brauchen wir genau?] | | | [Anforderungskatalog] | |
| Anbieter auswählen | [Wer erfüllt das?] | | [Peer Insights, Referenzen] | | |
| Absichern | [Stimmt, was der Anbieter sagt?] | | [Referenzcalls, PoC] | | |
| Konsens herstellen | [Wie überzeugen wir die anderen?] | | | [Business Case, Einseiter] | |

### B4. Wechselkräfte und der Default

| Kraft | Inhalt | Beleg | Konf. |
|---|---|---|---|
| Der Default (was sie heute tun) | [ ] | | |
| Druck weg vom Default | [ ] | | |
| Anziehung zu uns | [ ] | | |
| Gewohnheit, die festhält | [ ] | | |
| Angst vor dem Wechsel | [ ] | | |

### B5. Kaufprozess in Zahlen und Formalien (DACH)

| Feld | Inhalt | Quelle |
|---|---|---|
| Dauer vom ersten Kontakt bis Vertrag (Median, je Segment) | [ ] | |
| Anzahl beteiligter Personen | [ ] | |
| Formale Schritte | [IT-Sicherheitsfragebogen, AVV und Datenschutzprüfung, Betriebsrat (bei Mitarbeiterdaten), Einkauf, Ausschreibung ab …] | |
| Budgetzyklen | [Budgetplanung im Herbst, Freigabe ab …] | |
| Rolle von Analysten, Peer Insights, Referenzen | [ ] | |
| Häufigster Grund für „keine Entscheidung“ | [ ] | Win/Loss |

---

## Teil C · Personas im Buying Center

> Nur so viele Personas wie es Rollen mit **unterschiedlicher** Kaufeinsicht gibt (meist 3–5). Keine fiktiven Namen, Hobbys oder Fotos.

### Persona: [Rolle, z. B. Head of Controlling]

| Feld | Inhalt | Beleg | Konf. |
|---|---|---|---|
| Typische Titel, Berichtsweg | [ ] | | |
| Rolle im Kauf | [Entscheider / Champion / Nutzer / technischer Prüfer / Einkauf / Blocker] | | |
| Woran sie gemessen wird | [KPIs, Ziele] | | |
| **Auslöser für sie** | [Was macht das Thema für diese Person jetzt dringend?] | | |
| **Erfolg für sie** | [beruflich: Ergebnis · persönlich: Ansehen, Entlastung, Karriere] | | |
| **Hürden und Ängste** | [persönliches Risiko, Vorerfahrungen, Aufwand] | | |
| **Entscheidungskriterien** | [in ihren Worten, Rangfolge] | | |
| **Rolle im Kaufweg** | [welche Kaufaufgaben, wann sie eintritt, Einfluss hoch/mittel/niedrig] | | |
| Skepsis-Profil | [Grundannahme über Anbieter wie uns; was sie sofort abschreckt] | | |
| Quellen und Vertraute | [Analysten, Peers, Verbände, Communities, Events, Medien] | | |
| Champion-Eignung | [Hat sie Einfluss? Was gewinnt sie persönlich? Kann sie intern Mehrheiten organisieren?] – nur für mögliche Champions | | |
| Sprachbank | Problemwörter: [ ] · Suchbegriffe: [ ] · Wörter, die ziehen: [ ] · Wörter, die abschrecken: [ ] | | |
| Häufige Einwände | [Einwand → Hinweis auf Antwort und Beleg in 04] | | |
| Was sie von uns braucht | [je Kaufaufgabe: Asset oder Beleg] | | |

**Eine Szene aus ihrem Alltag** (3–5 Sätze, aus Interviews verdichtet, keine Erfindung):
> [ ]

**Wörtliche Belege** (kurz, mit Quelle, ohne Personennamen):
- „[…]“ – [Interview, Datum, Branche/Größe]

*(Block je Persona wiederholen.)*

### Buying-Center-Übersicht

| Rolle | Einfluss | Tritt ein bei Kaufaufgabe | Wichtigstes Kriterium | Größte Hürde | Bester Beleg (Proof-ID) |
|---|---|---|---|---|---|
| [ ] | | | | | |

---

## Teil D · Validierung und Pflege

| Feld | Inhalt |
|---|---|
| Offene Annahmen (Konf. A) | [Liste mit Plan zur Prüfung] |
| Nächste Interviews | [Anzahl, Zielgruppe: gewonnen / verloren / Status quo] |
| Review-Rhythmus | [halbjährlich und nach jedem Win/Loss-Review mit auffälligen Mustern] |
| Prüfung mit Vertrieb | [Datum, Teilnehmende, Ergebnis] |
| ICP-Abweichungen | [Abschlüsse außerhalb des ICP oder Verluste im ICP der letzten 6 Monate – Muster?] |

**Hypothesen zu Zielkunden und Botschaften**
| Hypothese | Status (im Test / bestätigt / verworfen) | Beleg (Kampagne, Antwortquote, Deals, Calls) | Seit |
|---|---|---|---|
| [z. B. „Neue CFOs im Mittelstand reagieren auf den Excel-Default“] | im Test | | |

**Rückfluss:** Erkenntnisse aus Calls (`deal-coach`, `win-loss-analysis`) und Kampagnen (`abm-play`, `market-moment-campaign`) landen als Änderungsvorschlag hier – nie direkt.

## Änderungshistorie

| Version | Datum | Änderung | Freigabe |
|---|---|---|---|
| 0.2 | [ ] | Vorlage erweitert: beste Kunden, Situation, Signale, Tiers, Anti-ICP mit Alternative, fünf Kaufeinsichten, Kaufaufgaben, Wechselkräfte, DACH-Formalien, qualitative Personas | [ ] |
