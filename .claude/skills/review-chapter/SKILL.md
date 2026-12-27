---
name: review-chapter
description: Lässt ein Kapitel oder einen Abschnitt der Masterarbeit aus Betreuersicht prüfen, ohne den Text zu ändern.
argument-hint: "[nr, z. B. 2 oder 5.2 | alle]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Edit, Bash(uv run python thesis/tools/thesis.py *), Bash(git diff *)
---

# Review: $ARGUMENTS

1. `uv run python thesis/tools/thesis.py check thesis/kapitel/<datei>` ausführen; bei `alle` ohne Datei und mit `--final`.
2. `thesis-reviewer` starten, bei Kapitel 4 und 6 parallel `ml-auditor`. Bei `alle` je Kapitel ein Auftrag, danach selbst prüfen: gleiche Begriffe, keine Dubletten, jede Forschungsfrage in 1.2 gestellt, in 6 geprüft, in 7 und 8 beantwortet.
3. Befunde nach Schweregrad zusammenführen, die drei wichtigsten Änderungen zuerst.
4. Den Kapiteltext nicht ändern. Zeile in `thesis/ki-nutzung.md` mit Zweck „Review“ ergänzen.
