---
name: write-chapter
description: Entwirft ein Kapitel oder einen Abschnitt der Masterarbeit – Argumentationsplan, Freigabe, Entwurf, Review, KI-Protokoll.
argument-hint: "[nr, z. B. 2 oder 5.2] [--nur-gliederung]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Edit, Write, Bash(uv run python thesis/tools/thesis.py *), Bash(git status), Bash(git log *), Bash(git diff *)
---

# Abschnitt entwerfen: $ARGUMENTS

## 1. Vorbedingungen
- Eintrag in `thesis/gliederung.md` und Kommentar `wartet-auf` in der Kapiteldatei lesen. Fehlt die Voraussetzung, sage was fehlt und schlage einen Abschnitt vor, der jetzt geht. Bei „Zahlen: datensatz“ ist der Methodenteil schreibbar, Ergebnisse bleiben `{{ERGEBNIS: …}}`.
- `thesis/ki-nutzung.md`, Status der Genehmigung: Ist er offen, weise einmal darauf hin, dass der Text ein interner Arbeitsentwurf ist. Schränkt die Genehmigung den Umfang ein, halte dich daran.
- Status `ueberarbeitet` oder `final`: nachfragen, bevor eigener Text des Nutzers geändert wird.

## 2. Argumentationsplan
Lege je Abschnitt vor:
- Kernaussage in einem Satz und ihr Beitrag zur Forschungsfrage,
- Absätze in Reihenfolge: Aussage, Beleg (Zitierschlüssel, Codestelle, Ergebnisdatei), Folgerung,
- geplante Abbildungen und Tabellen,
- fehlende Belege (für `/research`),
- zwei bis vier Fragen, deren Antwort nur der Nutzer geben kann (Position, Abwägung, Schwerpunkt).

**Warte auf Freigabe und Antworten.** Bei `--nur-gliederung` endet der Workflow hier: Den Plan als Kommentar in den Abschnitt schreiben, Status bleibt `offen`, weiter mit Schritt 5.

## 3. Entwurf
Starte `thesis-writer` mit freigegebenem Plan und Antworten, einen Abschnitt je Auftrag. Abschnitte desselben Kapitels nacheinander, damit sie anschließen. Bei einem ganzen Kapitel danach Überleitung und Zwischenfazit.

## 4. Review
Starte `thesis-reviewer` für die geänderten Abschnitte, bei Kapitel 4 und 6 zusätzlich `ml-auditor`. BLOCKER und MAJOR gehen zurück an `thesis-writer`, höchstens zwei Runden; was dann offen ist, bekommt einen Marker.

## 5. Protokoll und Übergabe
- Zeile in `thesis/ki-nutzung.md` ergänzen (Datum, Modell, Zweck, Abschnitt, Befehl); „Eigene Überarbeitung“ bleibt leer.
- Commit `docs(thesis): Entwurf <nr>` vorschlagen und erst nach Bestätigung ausführen; so bleibt der Rohentwurf von der Überarbeitung unterscheidbar.
- Ausgeben: Verdict, Wörter gegen Ziel, offene Marker und **deine Aufgaben**: Quellen im Original lesen, `{{SEITE}}` und `{{EIGENLEISTUNG}}` auflösen, in eigenen Worten überarbeiten, Status auf `ueberarbeitet` setzen.

Abgeschlossen, wenn die Prüfung keinen FEHLER meldet, das Verdict ANNEHMBAR ist oder jeder Restbefund einen Marker hat und das Protokoll die Zeile enthält.
