---
name: colab-notebook
description: Aufbau und Regeln für die dünnen Trainings-Notebooks in Google Colab bzw. Uni-Jupyter. Use when creating or editing notebooks or Colab setup docs.
paths:
  - "notebooks/**"
  - "docs/colab.md"
user-invocable: false
---

# Colab Notebook

Das Notebook ist die Steuerzentrale; Fachlogik lebt in `lp`.

## Zellen von `01_training.ipynb`
1. Zweck (Markdown), `!python --version`, GPU-Check (`torch.cuda.is_available()`).
2. Drive mounten, `OUTPUT_DIR` im Drive setzen.
3. Installation: `pip install -r requirements.txt` und `pip install "git+https://github.com/<user>/leadership-potential.git@<commit>"`; Tokens über `google.colab.userdata.get(...)`.
4. Daten laden über `lp.datasets` aus dem freigegebenen Ablageort; ohne Datensatz Dummy-Daten mit sichtbarem Hinweis. Ob der Datensatz in Colab liegen darf, steht im Decision Record zum Datentor.
5. Config wählen: `MODE = "quick" | "full"`.
6. `lp.training.run(config_path, OUTPUT_DIR)`.
7. Ergebnisse anzeigen: Tabellen aus `metrics_table.md`, Plots aus `figures/`.
8. `lp.training.final` + `lp.bundle.export` → Bundle-Zip im Drive.

## Regeln
- Commit-Hash in Zelle 3 fest eintragen, damit Läufe reproduzierbar sind.
- Ausgaben zeigen nur Aggregate; `nbstripout` entfernt Ausgaben beim Commit.
- Läuft lokal mit `uv run jupyter nbconvert --execute` im quick-Modus (Abnahmetest).
