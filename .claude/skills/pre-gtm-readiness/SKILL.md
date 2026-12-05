---
name: pre-gtm-readiness
description: Prüft vor jeder größeren GTM-Investition, ob das Fundament trägt - drei Ebenen mit je einer Käuferfrage (Produkt - Was ist es wert? Zielgruppe - Wen interessiert es? Markt - Warum sollte man es glauben?), Ampel je Ebene, die fünf größten Lücken und 90-Tage-Plan. Verwenden bei Pre-GTM-Readiness, GTM-Check, Fundament-Check, Diagnose vor dem Skalieren, Due Diligence für Positionierung oder "sind wir bereit für mehr Vertrieb, Marketing oder KI".
---

# Pre-GTM-Readiness

Bevor ein Unternehmen mehr Geld in Vertrieb, Kampagnen oder KI steckt, beantwortet dieser Skill drei Fragen, die sich jeder Käufer ohnehin stellt. Er ist die Diagnose vor dem Aufbau: Was er findet, bauen danach die Builder-Skills.

| Ebene | Käuferfrage | Was geprüft wird | Wissenskern | Builder-Skill bei Lücke |
|---|---|---|---|---|
| **1 · Produkt** – Story und Wert | Was ist es wert? | Positionierung, Differenzierung gegen alle Alternativen inkl. „nichts tun“, Messaging, Value Story | 02, 05 | `positioning-workshop`, `strategic-narrative`, `product-intake` |
| **2 · Zielgruppe** – wen es interessiert | Wen interessiert es – und warum jetzt? | ICP aus besten Kunden, Auslöser, Buying Center, Kaufentscheidung | 01 | `icp-builder`, `customer-research` |
| **3 · Markt** – Glaubwürdigkeit | Warum sollte man es uns glauben? | Belege und Referenzen, Wettbewerb, Analysten; dazu die Umsetzung: Unterlagen (Website, Deck), Vertrieb (Pitch, Battlecards), Marketing-Reviews, Prozesse (Freigabe, Rhythmus) | 03, 04, 06 | `proof-harvest`, `competitor-profile`, `analyst-radar`, `messaging-check`, `sales-narrative` |

Die Reihenfolge ist zwingend: Ohne klaren Wert hilft keine Zielgruppe, ohne Zielgruppe überzeugt kein Beleg.

## Auslöser
- Vor einer Investition in Vertrieb, Marketing, Tools oder KI (neue SDRs, Kampagne, neues Segment, neuer Markt)
- Neue Führungskraft (CEO, CRO, CMO) braucht in 90 Tagen ein Bild
- Wachstum stockt, Win-Rate sinkt, Zyklen werden länger
- Als Einstieg in ein Kundenprojekt, vor `knowledge-core-setup`
- Für Investoren: Portfolio-Unternehmen vor einem Wachstumsschub

## Inputs
- Website, Pitch-Deck, zwei bis drei aktuelle Vertriebs- und Marketing-Assets
- CRM-Export 12 Monate (gewonnen, verloren, keine Entscheidung) – wenn verfügbar
- 6–10 Interviews in 3 Wochen: Geschäftsführung, Vertrieb (2), Marketing, Produkt, CS, 2–3 Kunden, 1–2 verlorene Deals (Leitfäden: `company-voice-profile/references/strategy-interview.md`, `icp-builder/references/buyer-interview.md`)
- Vorhandene Dateien in `knowledge-core/`

## Schritte
1. **Narrativ-Inventar** (aus `knowledge-core-setup`, Schritt 3b): je Team 3–5 wörtliche Beispiele, wie es das Unternehmen beschreibt. Die Streuung ist bereits ein Befund für Ebene 1.
2. **Je Ebene die Prüffragen beantworten** – Scorecard in [references/scorecard.md](references/scorecard.md). Jede Antwort mit Beleg (Interview, Datum; CRM-Kennzahl; Asset). Ohne Beleg: höchstens „gelb“.
3. **Ampel je Ebene**:
   - **Grün** – steht, ist belegt, alle Teams nutzen es
   - **Gelb** – existiert, aber unbelegt oder uneinheitlich
   - **Rot** – fehlt, oder jedes Team erzählt etwas anderes
4. **Assets gegen die Ebenen prüfen**: Website, Deck und eine Battlecard mit `messaging-check` (Vollprüfung). Was dort widerspricht, ist ein Befund für Ebene 3.
5. **Die fünf größten Lücken** priorisieren: Wirkung auf Umsatz × Aufwand. Eine rote Ebene 1 oder 2 geht immer vor Ebene 3.
6. **Entscheidung formulieren**: „Bereit zum Skalieren“, „Erst Belege aufbauen“ oder „Erst das Fundament legen“ – mit Begründung in drei Sätzen.
7. **90-Tage-Plan**: je Lücke Builder-Skill, Owner, Termin, Kennzahl. Wochen 1–4 schließen die rote Ebene, danach die gelben.
8. **Ergebnis-Workshop** mit dem Führungsteam (90 Minuten): Ampel, Lücken, Plan, Entscheidung.

## Qualitätsregeln
- Ampel nie ohne Beleg. „Grün“ braucht mindestens zwei unabhängige Quellen.
- Kundenstimmen wörtlich, kurz, ohne Namen; verlorene Deals immer einbeziehen.
- Wettbewerber fair darstellen; Analysten: keine Platzierung versprechen oder andeuten.
- Keine Lösungen vor der Diagnose: Empfehlungen erst in Schritt 6 und 7.
- Befunde über Personen sind tabu – es geht um das System, nicht um Schuld.
- DSGVO: Interviews mit Einwilligung, Transkripte in freigegebenen Systemen.

## Output
`outputs/pre-gtm-readiness/JJJJ-MM-TT-<unternehmen>.md` mit Kopf nach `CLAUDE.md`:
```
## Entscheidung (3 Sätze)
## Ampel
| Ebene | Käuferfrage | Ampel | Begründung | Belege |
## Narrativ-Inventar (Abweichungen)
## Die fünf größten Lücken
| # | Lücke | Ebene | Wirkung | Aufwand | Builder-Skill | Owner | Termin |
## 90-Tage-Plan
## Änderungsvorschläge für den Wissenskern
## Offene Fragen
```
Dazu eine Fassung als Einseiter für das Führungsteam.

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2** (Befund für die Führung); Änderungen am Wissenskern daraus: Stufe 3. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM; Ergebnis-Workshop mit Geschäftsführung.

---
Inspiriert von April Dunfords öffentlich beschriebener Reihenfolge der Positionierungsbausteine, Adele Revellas „5 Rings of Buying Insight“ (Buyer Persona Institute) und dem Gedanken „Belege vor Behauptungen“ aus `product-marketing` (coreyhaines31/marketingskills, MIT). Eigene Struktur und Formulierung. Nicht mit den genannten Personen verbunden.
