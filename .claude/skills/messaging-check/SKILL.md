---
name: messaging-check
description: Prüft Texte und Assets (Website, Deck, E-Mail, Kampagne, Whitepaper) gegen Positionierung, Messaging-Architektur, Belege und Glossar. Verwenden, wenn ein Asset geprüft, freigegeben oder auf Konsistenz mit dem Messaging getestet werden soll.
---

# Messaging-Check

## Auslöser
Bei jedem neuen oder überarbeiteten Asset vor Veröffentlichung oder Verteilung an den Vertrieb.

## Inputs
- Das zu prüfende Asset (Text, Datei oder URL)
- `knowledge-core/02-positioning-messaging.md` (Säulen, erlaubte Claims, Glossar)
- `knowledge-core/04-proof-library.md` (Status der Belege)
- `knowledge-core/01-icp-personas.md` (Zielpersona des Assets)
- `knowledge-core/00-company.md` (Ton, verbotene Wörter)

## Schritte
1. Zielpersona und Zweck des Assets bestimmen.
2. Jede Kernaussage einer Messaging-Säule zuordnen. Aussagen ohne Säule markieren.
3. Jeden Claim gegen die Proof Library prüfen: freigegeben, intern, fehlt.
4. Glossar und Ton prüfen (verbotene Wörter, falsche Begriffe, Ansprache).
5. Passung zur Persona prüfen: Spricht das Asset ihre Ziele und Sorgen an?
6. Konkrete Änderungsvorschläge formulieren – Originalsatz → Vorschlag → Begründung.

## Qualitätsregeln
- Prüfen, nicht neu schreiben: maximal die nötigen Änderungen vorschlagen.
- Jeder Hinweis verweist auf die Stelle im Asset und die Regel im Wissenskern.

## Output
`outputs/messaging-check/JJJJ-MM-TT-<asset>.md`

```
Ergebnis: [Freigabe empfohlen / Freigabe nach Änderungen / Überarbeitung nötig]

## Abdeckung der Säulen
| Säule | Abgedeckt? | Stelle |
## Claims
| Claim | Beleg-ID | Status |
## Änderungsvorschläge
| Original | Vorschlag | Grund |
```

## Freigabe
Senior PMM entscheidet über die Veröffentlichung.
