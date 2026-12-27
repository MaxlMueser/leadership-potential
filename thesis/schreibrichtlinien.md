# Schreibrichtlinien

Quelle, wenn nicht anders markiert: Richtlinien für wissenschaftliches Arbeiten des Lehrstuhls (Fassung 06.05.2024). [Projekt] = eigene Festlegung.

## Umfang und Aufbau
- Rund 60 Textseiten: Einleitung ca. 10 %, Grundlagen ca. 20 %, eigener Teil ca. 60 %, Schluss ca. 10 %.
- Reihenfolge: Deckblatt, Abstract, Gliederung, Verzeichnisse, Text, Anhang, Literaturverzeichnis, Ehrenwörtliche Erklärung.
- Höchstens vier Gliederungsebenen; auf jeder Ebene mindestens zwei Punkte; kein Punkt nach der letzten Ziffer.
- Zwischen einer Überschrift und der ersten Unterüberschrift steht eine Überleitung.
- Kapitel 2 bis 7 enden mit einem kurzen Zwischenfazit ohne eigene Überschrift [Projekt: Form].

## Sprache
- Keine Ich-, Wir- oder man-Form. Aktiv und sachlich: „Die Arbeit vergleicht …“, „Abschnitt 4.6 legt … fest“.
- Zahlen bis zwölf ausschreiben, außer bei Einheiten, Kennzahlen und Nummern.
- Fachbegriffe beim ersten Auftreten definieren, danach unverändert verwenden. Etablierte englische Begriffe bleiben englisch.
- Jeder Absatz hat eine Kernaussage [Projekt]. Keine Floskeln, keine Wertungen ohne Beleg.
- Befunde vorsichtig formulieren: SHAP und Korrelationen zeigen Zusammenhänge, keine Ursachen [Projekt].

## Zitieren (APA 7)
- Belege als `[@schluessel, S. 12]` oder `@schluessel [S. 12]`. Schlüssel stehen in `literatur.bib`.
- **Seitenzahl auch bei indirekten Zitaten.** Ist sie nicht am Original geprüft, steht `{{SEITE}}`: `[@silzer2009pearls, {{SEITE}}]`.
- Originalquelle statt Sekundärquelle; wenige direkte Zitate.
- Peer-reviewte Literatur zuerst. Graue Literatur im Text als solche benennen.
- Neue Quellen nur nach Prüfung von DOI, Autoren, Jahr und Titel eintragen. Keine Quelle aus dem Gedächtnis.
- Eine Quelle belegt nur, was in ihr steht. Ist der Inhalt nicht im Original oder im geprüften Dossier gelesen, steht `{{OFFEN: Beleg prüfen}}`.

## Abbildungen und Tabellen
- Beschriftung darunter, zentriert: `Abb. 1: Titel (in Anlehnung an …)`. Bei eigenen Darstellungen kein „Eigene Erstellung“.
- Schreibweise: Abbildung als `![Abb. 1: Titel](datei.png)`. Tabelle ohne pandoc-Caption (die stünde darüber), stattdessen direkt nach der Tabelle:
  ```
  ::: {custom-style="Table Caption"}
  Tab. 1: Titel
  :::
  ```
- Jede Abbildung und Tabelle wird im Text angesprochen.
- Dateien in `thesis/abbildungen/`; Ergebnisgrafiken stammen aus `reports/`.
- Fußnoten nur für Ergänzungen, nicht für Quellen.

## Platzhalter

| Marker | Bedeutung | Wer löst ihn auf |
|---|---|---|
| `{{ERGEBNIS: was, Quelle}}` | Zahl aus dem echten Lauf fehlt | Claude aus `reports/`, nach dem Datentor |
| `{{SEITE}}` | Seitenzahl am Original prüfen | Nutzer |
| `{{OFFEN: was}}` | Inhalt oder Beleg fehlt | je nach Eintrag |
| `{{EIGENLEISTUNG: Frage}}` | Hier braucht es Position, Begründung oder Interpretation des Nutzers | Nutzer |

Vor der Abgabe darf kein Marker mehr vorhanden sein (`thesis.py check --final`).

## Format (in `vorlage.docx` angelegt)
- Times New Roman 12, Blocksatz, Zeilenabstand 1,5; Überschriften Arial fett 14 bzw. 12; Beschriftungen und Fußnoten 10; Quellcode Courier.
- Ränder: oben 2,5 cm, links 3,0 cm, rechts 2,5 cm, unten 1,5 cm. Seitenzahl oben rechts, Verzeichnisse römisch, Text arabisch.
- Endlayout in Word: Deckblatt der Fakultät, Abbildungs-, Tabellen- und Abkürzungsverzeichnis, Fortsetzung der römischen Zählung ab dem Anhang, Erklärungen.
