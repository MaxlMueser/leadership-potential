---
name: decision-log
description: Hält eine Designentscheidung als Decision Record mit Kapitelbezug und Literaturbedarf für die Thesis fest.
argument-hint: "[thema]"
disable-model-invocation: true
---

# Decision Record: $ARGUMENTS

Starte `docs-scribe` mit diesem Auftrag:

Lege `thesis/entscheidungen/<nächste Nummer>-<thema-kebab-case>.md` an:
```
# <Nummer> <Titel>
Status: entschieden | vorläufig     Datum: <heute>     Anforderungen: R..
Kapitel: <z. B. 4.3 Imputation>
## Kontext
## Optionen (je Vor- und Nachteile)
## Entscheidung
## Begründung (mit Evidenz: Ergebnisdatei, Code-Fundstelle, Literatur)
## Konsequenzen und Limitationen
## Offene Literaturbelege
```
Wenn unter „Begründung“ eine Literaturaussage ohne verifizierte Quelle steht, starte anschließend `deep-researcher` mit genau dieser Aussage und trage das Ergebnis nach.
