# Governance, Qualität und Datenschutz

> Hinweis: Diese Seite ist eine Arbeitsgrundlage, keine Rechtsberatung. Klären Sie die Punkte mit Ihrer Datenschutzbeauftragten.

## Freigabestufen

| Stufe | Beispiele | Freigabe |
|---|---|---|
| Intern, nur PMM | Radar-Rohnotizen, Analysen | keine |
| Intern, Teams | Battlecards, Deal-Coach, Sales-Q&A | Senior PMM |
| Extern | Website, Kampagnen, Analystenbriefings | Senior PMM + fachlich Verantwortliche |
| Wissenskern | jede Änderung | Senior PMM (Pull Request) |

## Qualitätsregeln für alle Outputs

1. Jede Aussage hat eine Quelle oder ist als Hypothese markiert.
2. Claims nur aus `04-proof-library.md` mit Status „freigegeben“.
3. Wettbewerber fair und belegt darstellen.
4. Stichprobe: Der Senior PMM prüft monatlich 10 % der Outputs gegen ihre Quellen.

## Datenschutz (DSGVO)

- **Call-Transkripte und CRM-Notizen enthalten personenbezogene Daten.** Rechtsgrundlage, Information der Gesprächspartner und Löschfristen vorab klären.
- **Auftragsverarbeitung:** AI- und Tool-Anbieter nur mit AV-Vertrag und passender Datenverarbeitung (z. B. EU-Datenresidenz, wo gefordert).
- **Datensparsamkeit:** Für Analysen nur benötigte Felder exportieren; Namen auf Kundenseite in Outputs pseudonymisieren.
- **Keine Transkripte in private, nicht freigegebene AI-Konten.**
- **Speicherorte:** `outputs/` enthält keine Rohdaten mit Personenbezug; Rohdaten bleiben in den Quellsystemen.

## Risiken und Gegenmaßnahmen

| Risiko | Gegenmaßnahme |
|---|---|
| AI erfindet Fakten | Quellenpflicht, Freigabe, Stichproben |
| Wissenskern veraltet | Quartalsweiser Messaging-Refresh, Versionsnummer |
| Teams ignorieren Outputs | Outputs in bestehende Kanäle (CRM, Slack), Nutzung als KPI |
| Abhängigkeit vom Berater | Übergabe ab Tag 61, internes PMM betreibt die Skills |
