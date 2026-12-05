---
name: company-voice-profile
description: Erstellt 00-company.md - Steckbrief, Produkte, Systeme, Ziele sowie Sprache und Ton (We are / We are not, Ton je Kontext, Wortliste) aus Website, Decks und Texten des Unternehmens. Verwenden bei Unternehmensprofil, Brand Voice, Tonalität, Styleguide oder als erster Schritt beim Aufbau des Wissenskerns.
---

# Unternehmensprofil und Tonalität

## Inputs
- Website (Startseite, Produkt, Preise, Über uns, Karriere, Blog), Pitch- und Vertriebsdecks
- Texte, die nachweislich gut funktioniert haben (Top-E-Mails, Landingpages mit hoher Conversion), Texte der Gründer
- Optional: Call-Transkripte guter Vertriebsgespräche
- Vorlage: `knowledge-core/00-company.md`

## Schritte
1. **Steckbrief** aus öffentlichen Quellen füllen; jede Angabe mit Quelle und Datum. Kategorie so formulieren, wie Kunden danach suchen würden – nicht als Slogan.
2. **Produkte**: je Produkt Zielgruppe, Nutzen in einem Satz, Preismodell (nur wenn öffentlich oder vom Kunden bestätigt).
3. **Systeme** abfragen (CRM, Call-Aufzeichnung, Kommunikation, Ablage) – das bestimmt, welche Skills später automatisch laufen können.
4. **Tonalität aus echten Texten ableiten, nicht aus Adjektiven im Meeting**:
   - 3–5 Merkmale als Tabelle **„Wir sind … / Wir sind nicht …“**; je Merkmal ein echter Satz aus vorhandenen Texten als Beleg.
   - **Stimme bleibt, Ton passt sich an**: Matrix für Kontexte (Website, Vertrieb, Support, Launch, Wettbewerbsvergleich, Analysten) mit Förmlichkeit, Energie, technischer Tiefe und einem Beispielsatz.
   - **Ansprache**: Sie/du je Kontext.
   - **Wortliste**: Begriffe, die wir prägen; Wörter, die wir nie verwenden – jeweils mit Grund.
5. **Ziele des Jahres** nur von der Geschäftsführung übernehmen, nicht ableiten.

## Qualitätsregeln
- Widersprüche zwischen Quellen (z. B. Website duzt, Deck siezt) offen benennen.
- Beim Wettbewerbskontext gilt immer: selbstbewusst, aber fair und belegt.

## Output
Entwurf von `00-company.md` in `outputs/knowledge-core-setup/JJJJ-MM-TT-00-company.md`, ergänzt um:
```
## Sprache und Ton (Ergänzung)
| Wir sind | Wir sind nicht | Beleg (Originalsatz, Quelle) |
| Kontext | Förmlichkeit | Energie | Technische Tiefe | Beispielsatz |
## Offene Fragen
```

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 3**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Geschäftsführung und Senior PMM. Danach Übernahme nach `knowledge-core/00-company.md` (Version 1.0).

---
Inspiriert von: `brand-voice` / `guideline-generation` (anthropics/knowledge-work-plugins) – We are/We are not, Stimme vs. Ton; `product-marketing` (coreyhaines31/marketingskills, MIT) – Tonalität aus bewährten Texten statt Adjektiven.
