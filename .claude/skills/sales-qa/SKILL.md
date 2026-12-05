---
name: sales-qa
description: Beantwortet Fragen von Vertrieb und Customer Success zu Produkt, Positionierung, Wettbewerb, Belegen und Preisen ausschließlich aus dem Wissenskern. Verwenden bei schnellen Vertriebsfragen wie "dürfen wir sagen, dass…", "haben wir eine Referenz für…", "wie antworte ich auf…".
---

# Sales-Q&A

## Auslöser
Laufend, z. B. als Assistent in einem Slack- oder Teams-Kanal.

## Inputs
Ausschließlich `knowledge-core/` und freigegebene Outputs (Status „Freigegeben“) aus `outputs/battlecard-update/` und `outputs/launch-kit/`.

## Schritte
1. Frage verstehen; bei Mehrdeutigkeit eine Rückfrage stellen.
2. Antwort aus dem Wissenskern ableiten, mit Verweis auf Datei und Abschnitt.
3. Wenn die Antwort nicht im Wissenskern steht: das klar sagen, nichts erfinden, Frage an PMM weiterleiten und als Lücke protokollieren.

## Qualitätsregeln
- Kurz: maximal 5 Sätze plus Quelle.
- Bei Claims immer Beleg-ID und Status nennen; „intern“-Belege nicht für Kundenkommunikation freigeben.
- Keine Preise oder Rabatte zusagen, die nicht im Wissenskern stehen.

## Output
Direkte Antwort im Kanal; offene Fragen gesammelt in `outputs/sales-qa/JJJJ-MM-luecken.md` für den nächsten Messaging-Refresh.

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 0**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Antworten basieren nur auf freigegebenem Wissen; Lückenliste prüft PMM monatlich.
