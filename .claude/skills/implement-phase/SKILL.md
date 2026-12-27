---
name: implement-phase
description: Setzt eine Phase aus docs/bauplan.md vollständig um – Plan, Code, Tests, Review-Gate, Decision Record.
argument-hint: "[phase, z. B. 0, 3A, 10]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Edit, Write, Bash(uv run *), Bash(make test), Bash(make lint), Bash(git status), Bash(git diff *)
---

# Phase $0 umsetzen

## 1. Plan
Prüfe zuerst, ob die Phase in der Reihenfolge aus `docs/bauplan.md`, Abschnitt 3.2 dran ist und ob sie das Datentor braucht (Abschnitt 5 in `docs/datenrestriktionen.md` leer = kein Datensatz). Ohne Datensatz entwickelst und testest du auf Dummy-Daten; Kriterien, die echte Daten verlangen, markierst du als „wartet auf Datensatz“ statt als erfüllt.

Lies Phase $0 in `docs/bauplan.md`, `docs/progress.md` und die betroffenen Module. Lege einen Plan vor: Dateien, Klassen/Funktionen mit Signaturen, Tests, offene Fragen. Führe jede Anforderung aus `docs/prototyp-vorgaben.md`, deren Spalte „Phase“ diese Phase nennt, mit ID und geplanter Umsetzung auf; bei UI-Arbeit zusätzlich die passenden Punkte aus `docs/ui-vorgaben.md`. **Warte auf Freigabe des Nutzers.**

## 2. Umsetzung
Implementiere den freigegebenen Plan in kleinen Schritten. Nach jedem Modul: `uv run pytest <zugehörige tests> -q`.

## 3. Lokale Prüfung
`make lint` und `make test` müssen grün sein. Behebe Fehler, bis beide grün sind.

## 4. Review-Gate
Starte parallel die Subagents:
- `code-reviewer` mit Scope `git diff HEAD`,
- `qa-tester` für jede neue öffentliche Funktion,
- `ml-auditor`, wenn Dateien in `src/lp/{features,training,synth,evaluation,explain}` geändert wurden.
Behebe jeden BLOCKER und MAJOR bzw. jeden FEHLER, dann wiederhole die betroffenen Prüfungen.

## 5. Dokumentation
Starte `docs-scribe` für einen Decision Record zu den wesentlichen Entscheidungen dieser Phase in `thesis/entscheidungen/` und aktualisiere `docs/progress.md`.

Gib ihm außerdem alle Abschnitte in `thesis/kapitel/`, deren Kommentar `wartet-auf` diese Phase nennt. Für jeden Abschnitt hält der Decision Record fest, was die Thesis daraus braucht: Entscheidung, Alternativen, Codestellen, Abbildungen, fehlende Belege. Ist ein Abschnitt schon geschrieben und durch die Phase überholt, nenne die Stelle.

## 6. Abschluss
Fasse zusammen: Abnahmekriterien und Anforderungs-IDs der Phase (je Zeile erfüllt/teilweise/nicht erfüllt mit Beleg), Verdicts, offene Punkte. Nenne die Thesis-Abschnitte, die jetzt schreibbar sind, als fertigen Befehl (`/write-chapter 5.2`). Schlage eine Commit-Nachricht nach `code-style.md` vor und committe erst nach Bestätigung.

Die Phase ist abgeschlossen, wenn jedes Abnahmekriterium der Phase mit Beleg erfüllt oder als „wartet auf Datensatz“ markiert ist, `make lint` und `make test` grün sind und alle Verdicts PASS, PASS WITH NOTES, SOUND oder SOUND WITH CAVEATS lauten.
