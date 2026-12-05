# Governance, Qualität und Datenschutz

> Hinweis: Diese Seite ist eine Arbeitsgrundlage, keine Rechtsberatung. Klären Sie die Punkte mit Ihrer Datenschutzbeauftragten.

## GTM-Kompass

Drei Fragen, die jeder Output vor der Freigabe beantworten muss. Wer sie mit Ja beantworten kann, braucht oft keine weitere Freigabe (siehe Stufen).

1. **Passt es zu uns?** Ton, Werte und Wortliste aus `00-company.md`
2. **Stützt es die Story?** Kern-Story und Säulen aus `02-positioning-messaging.md`, keine neue Behauptung
3. **Zahlt es auf ein GTM-Ziel ein?** Ein Ziel aus `00-company.md` (Pipeline, Win-Rate, Bindung, Sichtbarkeit) – welches?

Dazu die Belegfrage: Steht hinter jeder Zahl und jedem Claim eine freigegebene Proof-ID?

## Freigabestufen

Ziel: Der Senior PMM wird nicht zum Engpass. Teams entscheiden selbst, solange sie innerhalb der freigegebenen Story bleiben; nur Neues und Riskantes geht nach oben.

| Stufe | Wer gibt frei | Gilt für | Beispiele |
|---|---|---|---|
| 0 · Selbst | Ersteller oder Erstellerin, monatliche Stichprobe durch PMM | Varianten und Anwendungen freigegebener Inhalte; Kompass vollständig mit Ja; nur freigegebene Belege | Deal-Vorbereitung, Sales-Q&A-Antwort, Nachricht in einem freigegebenen ABM-Play, Story aus der Story-Bank erzählen, LinkedIn-Post auf Basis der Kern-Story |
| 1 · Fachlich | Team-Leitung (Vertrieb, Marketing, CS) | Neue interne Assets für ein Team ohne neue Claims | Onboarding-Plan, Business Case für einen Deal, Talk-Track-Variante |
| 2 · PMM | Senior PMM | Neue Assets mit Außenwirkung oder für mehrere Teams; Wettbewerbsaussagen | Pitch und Deck, Story-Bank, Battlecard, Launch-Kit, Kampagne, ABM-Play-Design, Radar, Win/Loss |
| 3 · Führung | Senior PMM plus Geschäftsführung, Fachbereich oder Kunde | Wissenskern, Kern-Story, Positionierung, Preise, Recht und Regulierung, Kundennamen, Analysten | Builder-Skills, `strategic-narrative`, `customer-story`, Analystenbriefing |

**Eine Stufe höher**, sobald einer dieser Punkte zutrifft:
- eine Kompass-Frage wird mit Nein oder „unklar“ beantwortet
- eine neue Zahl oder ein neuer Claim ohne freigegebene Proof-ID
- ein Wettbewerber, ein Kunde oder eine Person wird namentlich genannt
- Preise, Verträge, Recht, Regulierung oder Analysten sind berührt

Jeder Output nennt im Kopf seine Stufe (`Freigabe: Stufe 0 · selbst` usw.).

## Qualitätsregeln für alle Outputs

1. Jede Aussage hat eine Quelle oder ist als Hypothese markiert.
2. Claims nur aus `04-proof-library.md` mit Status „freigegeben“.
3. Wettbewerber fair und belegt darstellen.
4. Stichprobe: Der Senior PMM prüft monatlich 10 % der Outputs gegen ihre Quellen, bei Stufe 0 mindestens fünf je Team.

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
