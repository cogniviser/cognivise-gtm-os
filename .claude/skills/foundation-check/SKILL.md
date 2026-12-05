---
name: foundation-check
description: GTM-Fundament-Check vor jeder größeren GTM-Investition - prüft aus Käufersicht, ob Positionierung und Kundennutzen, Zielkunden und Kaufanlass sowie Differenzierung und Belege tragen; Ampel je Bereich, konkrete Erkenntnis, die fünf größten Lücken und 90-Tage-Plan. Verwenden bei GTM-Fundament-Check, GTM Readiness, Pre-GTM-Check, Diagnose vor dem Skalieren, Due Diligence für Positionierung oder "sind wir bereit für mehr Vertrieb, Marketing oder KI".
---

# GTM-Fundament-Check

Bevor ein Unternehmen mehr Geld in Vertrieb, Kampagnen oder KI steckt, prüft dieser Skill, ob das Fundament trägt. Er ist die Diagnose vor dem Aufbau: Was er findet, bauen danach die Builder-Skills.

Ausgangspunkt sind die drei Fragen, die Käufer stellen. Jede hat eine Aufgabe für Product Marketing.

| Der Käufer fragt | Aufgabe von Product Marketing | Was geprüft wird | Wissenskern | Builder-Skill bei Lücke |
|---|---|---|---|---|
| „Was bringt mir das?“ | **Positionierung und Kundennutzen** | Positionierung, Unterschied zu allen Alternativen inkl. „nichts tun“, Nutzen in Kundenworten | 02, 05 | `positioning-workshop`, `strategic-narrative`, `product-intake` |
| „Warum sollten wir uns jetzt damit befassen?“ | **Zielkunden und Kaufanlass** | ICP aus besten Kunden, Kaufanlässe, Buying Center, Kaufentscheidung | 01 | `icp-builder`, `customer-research` |
| „Warum gerade dieser Anbieter?“ | **Differenzierung und Belege** | Belege und Referenzen, Wettbewerb, Analysten; dazu Unterlagen (Website, Deck), Vertrieb (Pitch, Battlecards), Prozesse (Freigabe, Rhythmus) | 03, 04, 06 | `proof-harvest`, `competitor-profile`, `analyst-radar`, `messaging-check`, `sales-narrative` |

Die Reihenfolge ist zwingend: Ohne klaren Nutzen hilft keine Zielgruppe, ohne Zielgruppe überzeugt kein Beleg.

## Auslöser
- Vor einer Investition in Vertrieb, Marketing, Tools oder KI (neue Vertriebler, Kampagne, neues Segment, neuer Markt)
- Neue Führungskraft (CEO, CRO, CMO) braucht in 90 Tagen ein Bild
- Wachstum stockt, Win-Rate sinkt, Zyklen werden länger
- Eine bestehende PMM-Funktion soll neu aufgestellt werden
- Als Einstieg in ein Kundenprojekt, vor `knowledge-core-setup`
- Für Investoren: Portfolio-Unternehmen vor einem Wachstumsschub

## Inputs
- Website, Pitch-Deck, zwei bis drei aktuelle Vertriebs- und Marketing-Assets
- CRM-Export 12 Monate (gewonnen, verloren, keine Entscheidung) – wenn verfügbar
- 6–10 Gespräche in 3 Wochen: Geschäftsführung, Vertrieb (2), Marketing, Produkt, CS, 2–3 Kunden, 1–2 verlorene Deals (Leitfäden: `company-voice-profile/references/strategy-interview.md`, `icp-builder/references/buyer-interview.md`)
- Vorhandene Dateien in `knowledge-core/`

## Schritte
1. **Narrativ-Inventar** (aus `knowledge-core-setup`, Schritt 3b): je Team 3–5 wörtliche Beispiele, wie es das Unternehmen beschreibt. Die Streuung ist bereits ein Befund für den ersten Bereich.
2. **Je Bereich die Prüffragen beantworten** – Scorecard in [references/scorecard.md](references/scorecard.md). Antworten: Ja, Teilweise, Nein; „Nicht relevant“ nur, wo ein Kriterium für das Geschäftsmodell nicht zählt (z. B. Analysten). Jede Antwort mit Beleg (Gespräch, Datum; CRM-Kennzahl; Asset). Ohne Beleg: höchstens „Teilweise“.
3. **Ampel je Bereich**:
   - **Trägt** – steht, ist belegt, alle Teams nutzen es
   - **Lücken** – existiert, aber unbelegt oder uneinheitlich
   - **Fehlt** – fehlt, oder jedes Team sagt etwas anderes
4. **Assets gegen die Bereiche prüfen**: Website, Deck und eine Battlecard mit `messaging-check` (Vollprüfung). Widersprüche sind Befunde für den dritten Bereich.
5. **Erkenntnis formulieren**, nicht nur Ampel: ein bis zwei Sätze, die Stärke und größte Lücke verbinden und sagen, was vor der nächsten Investition zu tun ist. Beispiel: „Ihre Positionierung ist klar, aber Ihr Vertrieb kann den Unterschied zum Wettbewerb noch nicht belegen. Bevor Sie mehr Nachfrage erzeugen, sollten Sie diese Lücke schließen.“
6. **Wirtschaftlich priorisieren**: Jede Lücke bekommt eine Wachstumskennzahl, die sie bremst – Win-Rate, Zykluslänge, Deal-Größe, Pipeline-Qualität (Anteil ICP), Ramp-up-Zeit neuer Vertriebler oder Churn. Je Lücke festhalten: heutiger Wert, betroffener Umsatz oder Anteil der Pipeline, erwartete Wirkung als Spanne. Werte nur aus CRM oder Gesprächen; fehlt ein Wert, `[OFFEN: …]` statt Schätzung. Rang = Wirkung auf Umsatz × Dringlichkeit ÷ Aufwand. Eine Lücke im ersten oder zweiten Bereich geht bei gleichem Rang vor dem dritten. Die fünf größten Lücken kommen in den Bericht.
7. **Entscheidung**: „Bereit zum Skalieren“, „Erst Belege aufbauen“ oder „Erst das Fundament legen“ – mit Begründung in drei Sätzen.
8. **90-Tage-Plan**: je Lücke Builder-Skill, Owner, Termin, Kennzahl.
9. **Ergebnis-Workshop** mit dem Führungsteam (90 Minuten): Erkenntnis, Ampel, Lücken, Plan, Entscheidung.

## Qualitätsregeln
- Ampel nie ohne Beleg. „Trägt“ braucht mindestens zwei unabhängige Quellen.
- Kriterien, die für das Geschäftsmodell nicht zählen, als „nicht relevant“ werten statt das Ergebnis zu verzerren.
- Kundenstimmen wörtlich, kurz, ohne Namen; verlorene Deals immer einbeziehen.
- Wettbewerber und Alternativen fair darstellen; Analysten: keine Platzierung versprechen oder andeuten.
- Keine Lösungen vor der Diagnose: Empfehlungen erst in Schritt 7 und 8.
- Wirkung immer als Spanne und mit Quelle; keine Umsatzversprechen. Die Bewertung zeigt, was eine Lücke heute kostet, nicht was ein Angebot garantiert.
- Bewertet wird das System, nie einzelne Personen.
- DSGVO: Gespräche mit Einwilligung, Transkripte in freigegebenen Systemen.

## Output
`outputs/foundation-check/JJJJ-MM-TT-<unternehmen>.md` mit Kopf nach `CLAUDE.md`:
```
## Erkenntnis (1–2 Sätze)
## Entscheidung (3 Sätze)
## Ampel
| Käuferfrage | Bereich | Ampel | Begründung | Belege |
## Narrativ-Inventar (Abweichungen)
## Die fünf größten Lücken
| # | Lücke | Bereich | Gebremste Kennzahl | Heutiger Wert | Betroffener Umsatz | Erwartete Wirkung (Spanne) | Aufwand | Builder-Skill | Owner | Termin |
## 90-Tage-Plan
## Änderungsvorschläge für den Wissenskern
## Offene Fragen
```
Dazu eine Fassung als Einseiter für das Führungsteam.

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2** (Befund für die Führung); Änderungen am Wissenskern daraus: Stufe 3. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM; Ergebnis-Workshop mit Geschäftsführung.

---
Früher `pre-gtm-readiness`; umbenannt, weil „Pre-GTM“ nach „noch nicht gestartet“ klingt. Inspiriert von April Dunfords öffentlich beschriebener Reihenfolge der Positionierungsbausteine, Adele Revellas „5 Rings of Buying Insight“ (Buyer Persona Institute) und dem Gedanken „Belege vor Behauptungen“ aus `product-marketing` (coreyhaines31/marketingskills, MIT). Eigene Struktur und Formulierung. Nicht mit den genannten Personen verbunden.
