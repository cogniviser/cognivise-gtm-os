---
name: messaging-check
description: Prüft Texte und Assets (Website, Deck, E-Mail, Post, Kampagne, Whitepaper) gegen GTM-Kompass, Positionierung, Kern-Story, Belege und Glossar und bestimmt die Freigabestufe - als 2-Minuten-Schnellcheck für Teams oder als Vollprüfung. Verwenden, wenn ein Asset geprüft, freigegeben oder auf Konsistenz mit dem Messaging getestet werden soll, oder bei "darf ich das so rausschicken".
---

# Messaging-Check

## Auslöser
Bei jedem neuen oder überarbeiteten Asset vor Veröffentlichung oder Verteilung an den Vertrieb.

## Zwei Modi
- **Schnellcheck (Standard für Teams):** nur Schritt 0. Ergebnis in fünf Zeilen. Ist alles Ja und Stufe 0, darf die Person selbst freigeben.
- **Vollprüfung:** Schritte 0–6, für Stufe 2 und 3 oder wenn der Schnellcheck ein Nein ergibt.

## Inputs
- Das zu prüfende Asset (Text, Datei oder URL)
- `knowledge-core/02-positioning-messaging.md` (Säulen, erlaubte Claims, Glossar)
- `knowledge-core/04-proof-library.md` (Status der Belege)
- `knowledge-core/01-icp-personas.md` (Zielpersona des Assets)
- `knowledge-core/00-company.md` (Ton, verbotene Wörter)

## Schritte
0. **Kompass und Stufe.**
   - Passt es zu uns? (00: Ton, Wortliste)
   - Stützt es die Story? (02: Kern-Story, Säulen – keine neue Behauptung)
   - Zahlt es auf ein GTM-Ziel ein? (00: welches Ziel)
   - Sind alle Zahlen und Claims mit freigegebener Proof-ID belegt?
   - Stufe nach `docs/governance.md` bestimmen, inklusive „eine Stufe höher“-Regeln.
1. Zielpersona und Zweck des Assets bestimmen.
2. Jede Kernaussage einer Messaging-Säule zuordnen. Aussagen ohne Säule markieren.
3. Jeden Claim gegen die Proof Library prüfen: freigegeben, intern, fehlt.
4. Glossar und Ton prüfen (verbotene Wörter, falsche Begriffe, Ansprache) und einen **Zinsser-Durchgang** machen: Sätze über 20 Wörter, Substantivketten, Passiv, Füllwörter, Gedankenstrich-Einschübe markieren und kürzer vorschlagen; ebenso das Gegenteil: gehäufte Satzfragmente und Antithesen („Nicht X. Sondern Y.“), die konstruiert wirken (`company-voice-profile/references/zinsser.md`).
5. Passung zur Persona prüfen: Spricht das Asset ihre Ziele und Sorgen an?
6. Konkrete Änderungsvorschläge formulieren – Originalsatz → Vorschlag → Begründung.

## Qualitätsregeln
- Prüfen, nicht neu schreiben: maximal die nötigen Änderungen vorschlagen.
- Jeder Hinweis verweist auf die Stelle im Asset und die Regel im Wissenskern.

## Output
`outputs/messaging-check/JJJJ-MM-TT-<asset>.md`

```
Ergebnis: [Freigabe empfohlen / Freigabe nach Änderungen / Überarbeitung nötig]
Kompass: Zu uns [ja/nein] · Story [ja/nein] · Ziel [ja/nein: welches] · Belege [ja/nein]
Freigabestufe: [0–3] – Grund

## Abdeckung der Säulen
| Säule | Abgedeckt? | Stelle |
## Claims
| Claim | Beleg-ID | Status |
## Änderungsvorschläge
| Original | Vorschlag | Grund |
```

## Freigabe
Nach der ermittelten Stufe: Stufe 0 gibt die Person selbst frei, Stufe 1 die Team-Leitung, ab Stufe 2 entscheidet der Senior PMM.
