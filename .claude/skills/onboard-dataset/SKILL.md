---
name: onboard-dataset
description: Datentor – nimmt den Datensatz der Betreuerin auf, ordnet Spalten den Vorgaben zu und passt Config, Gewichte und Experimentdesign nach Freigabe an.
argument-hint: "[name]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Edit, Write, Bash(uv run *)
---

# Datentor: $0

Maßgeblich ist `docs/datenrestriktionen.md`, Abschnitt 6; die Regeln dort (Abschnitte 1, 3, 4) gelten für jede Zuordnung.

1. **Erlaubnis.** Frage: Wer darf die Daten wo verarbeiten, wie lange, dürfen sie in ein Cloud-Notebook, darf ein KI-Werkzeug das aggregierte Profil lesen? Halte die Antworten als Decision Record fest. Ohne Erlaubnis für das Profil erklärst du nur die Schritte und lässt dir die Spaltenliste vom Nutzer geben.
2. **Ablage und Profil.** Der Nutzer legt die Datei selbst nach `data/raw/$0/` und führt `uv run python -m lp.datasets.profile --dataset $0` in seinem Terminal aus. Du liest nur das Profil, nie die Rohdatei.
3. **Zuordnung vorschlagen.** Tabelle: kanonisches Feld | Spalte | Stufe D/P/– | Rolle | Begründung | Risiko (Leakage, sensibel). Nicht passende Vorgaben ausdrücklich aufführen.
4. **Zielvariable prüfen** gegen Abschnitt 4: Bedeutung, Zeitpunkt, Klassenverteilung. Misst das Label nicht Führungspotenzial, benenne, was es misst und was das für FF2 bedeutet.
5. **Folgen berechnen:** Abdeckung des Gesamtscores, wegfallende Dimensionen, Änderung am Experimentdesign bei dieser Zeilen- und Klassenzahl.
6. **Freigabe abwarten.** Kein Schreiben vorher.
7. **Umsetzen:** Abschnitt 5 der Datenrestriktionen, `configs/datasets/$0.yaml`, Datensatzbezug in `configs/criteria.yaml` (Gewichte und Formel der Betreuerin bleiben unverändert), Datensatzstatus in `CLAUDE.md`, `docs/datasheet_$0.md` und Decision Records zu Zielvariable und Experimentdesign.
8. **Prüfen:** Tests, `ml-auditor` auf Zuordnung und Leakage, quick-Lauf auf dem Datensatz durch den Nutzer.
9. **Thesis:** Abschnitte nennen, die jetzt schreibbar sind (4.1, 4.2 …), und geschriebene Abschnitte, die angepasst werden müssen (3.1, 1.1, 7.2).

Abgeschlossen, wenn jedes Modell-Feature im Datensatz existiert, eine zulässige Rolle hat und der zugehörige Test grün ist.
