---
name: story-bank
description: Baut und pflegt eine Story-Bank mit kurzen, belegten Geschichten für Vertrieb und CS - 30 Sekunden bis 2 Minuten, je Situation, Persona und Einwand. Verwenden bei Sales Stories, Storytelling im Vertrieb, Anekdoten für Gespräche, Referenzgeschichten, "welche Geschichte erzähle ich, wenn…".
---

# Story-Bank

Reps erzählen ohnehin Geschichten – die Frage ist, ob sie Deals voranbringen. Ziel ist die kleinste Zahl an Geschichten, die die meisten Gesprächssituationen abdeckt, jede belegt und in eigenen Worten erzählbar.

## Auslöser
- Quartalsweise Pflege
- Neue Kundenstory, neuer Beleg, wiederkehrender Einwand aus `win-loss-analysis`
- Onboarding neuer Reps

## Inputs
- `04-proof-library.md`, freigegebene `customer-story`-Outputs
- Win/Loss, VoC, Call-Transkripte (Zitate nur wörtlich, kurz, mit Quelle)
- `01-icp-personas.md` (Einwände, Auslöser), Kern-Story

## Story-Typen
| Typ | Wann | Länge |
|---|---|---|
| Ursprung | Erstgespräch: „Warum gibt es euch?“ | 30 s |
| Default-Story | Käufer hält den Status quo für ausreichend | 60 s |
| Kunde wie Sie | Gleiche Branche oder Größe, ähnlicher Auslöser | 60–90 s |
| Einwand-Story | Preis, Risiko, Aufwand, „wir bauen selbst“ | 60 s |
| Wechsel-Story | Kunde kam vom Wettbewerber oder Eigenbau | 90 s |
| Scheitern und Lernen | Vertrauen durch Ehrlichkeit: was nicht passte | 60 s |
| Vision | Wo der Kunde in 2 Jahren stehen kann | 2 min |

## Schritte
1. **Sammeln.** Kandidaten aus Belegen, Calls, CS-Notizen. Pro Kandidat: Quelle, Freigabestatus, Segment.
2. **Auswählen.** Matrix Situation × Persona. Lücken markieren, Doppelungen streichen.
3. **Strukturieren.** Jede Story: Ausgangslage (Held und Default) → Wendepunkt (Auslöser, Entscheidung) → Ergebnis (Zahl mit Proof-ID) → Brücke zum Gegenüber („Wie ist das bei Ihnen?“).
4. **Anonymisieren.** Ohne Kundenfreigabe: Branche, Größe, Region statt Name. Keine Personennamen auf Kundenseite.
5. **Erzählbar machen.** Stichworte statt Fließtext, damit Reps frei erzählen. Ein Satz, den man sich merkt.
6. **Zuordnen.** Pro Story: Persona, Phase, Einwand, Wettbewerber (falls relevant).
7. **Prüfen.** Ablaufdaten der Belege, Freigaben, veraltete Produktstände.

## Qualitätsregeln
- Keine Story ohne Quelle. Erfundene „typische Kunden“ sind verboten.
- Zahlen nur aus 04, mit Ablaufdatum.
- Höchstens 12 Stories aktiv. Mehr merkt sich niemand.
- Der Kunde ist der Held, nicht der Rep und nicht das Produkt.

## Output
`outputs/story-bank/JJJJ-MM-TT-story-bank.md`: Matrix, Stories im Stichwortformat, Lückenliste, Änderungsvorschläge für 04.

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 2 für die Story-Bank; einzelne Stories erzählen ist Stufe 0**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Senior PMM; Stories mit Kundennamen zusätzlich mit Kundenfreigabe laut 04.

---
Inspiriert vom öffentlich beschriebenen Fünf-Schritte-Ansatz für Sales Storytelling von Scale Venture Partners („Selling through stories“, 2025) und dem Prinzip „Kunde als Held“. Eigene Formulierung.
