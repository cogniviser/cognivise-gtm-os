---
name: product-intake
description: Erstellt 05-product-roadmap.md aus Produktdokumentation, Release-Notes, Integrationsliste und Roadmap - inklusive Regeln, was extern oder im Deal genannt werden darf. Verwenden bei Produktwissen erfassen, Feature-Übersicht, Integrationen, Roadmap-Kommunikation.
---

# Produktwissen erfassen

## Inputs
- Produktdokumentation, Hilfe-Center, Release-Notes/Changelog der letzten 12 Monate
- Integrationsseite, Sicherheits- und Compliance-Seite (Zertifikate, Datenstandorte)
- Interne Roadmap (nur vom Produktteam bereitgestellt)
- Vorlage: `knowledge-core/05-product-roadmap.md`

## Schritte
1. **Kernfunktionen** listen: was sie löst, für welche Persona. Funktionen in Nutzen übersetzen, aber die Funktion selbst korrekt benennen.
2. **Differenzierung vorläufig markieren** (ja / nein / Gleichstand) – endgültig erst nach `competitor-profile`.
3. **Integrationen** mit Art (nativ, API, Partner) und Status.
4. **Release-Historie** aus dem Changelog: Datum, Release, Einschätzung des Launch-Tiers.
5. **Roadmap mit Kommunikationsregel** je Thema: extern nennbar? im Deal nennbar? nur unter NDA? Die Regel legt das Produktteam fest, nicht der Agent.

## Qualitätsregeln
- Keine Funktion aufnehmen, die nicht in Doku oder Release-Notes belegt ist.
- Roadmap-Themen ohne Kommunikationsregel gelten als „nicht nennbar“.

## Output
Entwurf in `outputs/knowledge-core-setup/JJJJ-MM-TT-05-product.md` plus Liste offener Fragen an das Produktteam.

## Freigabe
Freigabestufe laut `docs/governance.md`: **Stufe 3**. Vorher GTM-Kompass prüfen (Schnellcheck mit `messaging-check`).

Produktverantwortliche (Inhalt) und Senior PMM (Kommunizierbarkeit).
