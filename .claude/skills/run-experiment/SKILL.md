---
name: run-experiment
description: Führt einen Experimentlauf lokal im quick-Modus aus, prüft die Ablage in reports/ und bereitet den vollständigen Colab-Lauf vor.
argument-hint: "[quick|full] [config-pfad]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash(uv run *), Bash(make train-quick), Bash(git rev-parse *), Bash(git status)
---

# Experiment: $ARGUMENTS

1. **Vorbedingungen:** `git status` sauber (sonst Hinweis, dass der Lauf keinem Commit zuzuordnen ist); Config existiert und validiert gegen das pydantic-Modell. Stelle fest, ob der Lauf auf Dummy-Daten oder auf dem freigegebenen Datensatz läuft, und nenne es in jeder Ausgabe.
2. **quick:** `make train-quick` bzw. `uv run python -m lp.training.run --config <config> --mode quick`. Prüfe danach, dass `reports/<run_id>/` alle Dateien aus dem Skill `experiment-protocol` enthält.
3. **full:** nur nach dem Datentor (freigegebene `configs/datasets/<name>.yaml` mit Zuordnung in `docs/datenrestriktionen.md`, Abschnitt 5) und mit festgelegtem Experimentdesign als Decision Record; sonst abbrechen und auf `/onboard-dataset` verweisen. Lokal nicht ausführen. Gib stattdessen aus: aktuellen Commit-Hash (`git rev-parse HEAD`), die Zeile für Zelle 3 im Notebook, die gewählte Config, geschätzte Anzahl Fits (Modelle × äußere Folds × Trials × innere Folds) und die Empfehlung GPU ja/nein.
4. **Dummy-Lauf:** nur prüfen, ob die Pipeline durchläuft und der AUROC nahe 0,5 liegt; keine Rangfolge der Modelle berichten.
5. **Zusammenfassung (echter Lauf)** aus `metrics_table.md` und `stats_delong.csv`: Rangfolge der Modelle mit AUROC/PR-AUC und KI, auffällige Werte (z. B. AUROC > 0,95 → Leakage-Verdacht, an `ml-auditor` geben).

Abgeschlossen, wenn der Lauf vollständig abgelegt ist (quick) bzw. die Colab-Anweisungen vollständig sind (full). Zahlen nur aus den Ergebnisdateien zitieren.
