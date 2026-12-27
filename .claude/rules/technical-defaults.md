# Technical Defaults

Ausgangswerte für neue Konfigurationen und Module. Sobald ein Wert in `configs/*.yaml` oder `pyproject.toml` steht, ist die Datei maßgeblich; dieses Dokument nennt dann nur noch den Grund.

## Umgebung
- Python 3.12, Paketverwaltung mit `uv`; Befehle immer über `uv run …` (plattformunabhängig, auch unter Windows).
- Paketversionen fest gepinnt in `uv.lock`; `requirements.txt` wird per `make requirements` daraus erzeugt und vom Colab-Notebook installiert.
- Standardbefehle: `make test`, `make lint`, `make train-quick`, `make up`, `make down`, `make thesis-check`, `make thesis-build`. Fehlt `make`, die Befehle aus dem Makefile direkt mit `uv run` ausführen.

## Reproduzierbarkeit
- Ein globaler Seed `seed: 42` in `configs/experiment.yaml`, durchgereicht an numpy, scikit-learn, Optuna-Sampler, PyTorch und Synthesizer.
- Run-Verzeichnis `reports/<YYYYMMDD-HHMM>_<kurzname>/` mit `config.yaml`, `run_meta.json` (git_commit, dataset_hash, package_versions, Laufzeit), Ergebnisdateien.

## Daten
- Tabellarische Zwischenergebnisse als Parquet, Kennzahlen als JSON, Tabellen für die Thesis zusätzlich als CSV und Markdown.
- Kategoriale Spalten als `category`-Dtype, Ganzzahlen mit fehlenden Werten als `Int64`.
- Hold-out: stratifiziert 20 %, Indizes in `reports/<run_id>/split.json`.

## Experiment
Vorschlag bis zum Datentor; danach einmal an Zeilenzahl und Klassenverteilung angepasst und festgeschrieben.

| Parameter | Default | Grund |
|---|---|---|
| Äußere CV | StratifiedKFold(5, shuffle=True) | Bias-Varianz-Kompromiss bei Klassenungleichgewicht |
| Innere CV | StratifiedKFold(3, shuffle=True) | Rechenzeit |
| Optuna-Trials | 50 (full), 5 (quick) | gleiches Budget für TPE und Random |
| Zielmetrik HPO | average_precision | Klassenungleichgewicht |
| Bootstrap | 2000 Wiederholungen, stratifiziert, 95 %-KI | Standard für AUROC-KI |
| Signifikanzniveau | α = 0.05, Holm-Korrektur bei Mehrfachvergleichen | |
| Kalibrierung | CalibratedClassifierCV(method="isotonic", cv=5), bei n_pos < 200 "sigmoid" | Isotonic braucht viele Fälle |
| Schwellenwert | maximiert F1 auf Out-of-Fold-Vorhersagen der Trainingsdaten | kein Test-Leakage |
| quick-Modus | 10 % stratifizierte Stichprobe, 5 Trials, CTGAN 50 Epochen | Tests und Entwicklung |
| CTGAN (full) | 300 Epochen, GPU falls verfügbar | |
| SHAP | TreeExplainer; Hintergrund 500 Zeilen Stichprobe aus Training | Laufzeit |

## Prototyp
- Ampel: 0–59 kritisch (rot), 60–84 neutral mit Auflagen (gelb), 85–100 voll erfüllt (grün); Werte in `configs/criteria.yaml`.
- Upload: CSV oder XLSX, max. 10 MB, max. 10.000 Zeilen.
- API-Port 8000, UI-Port 8501, Postgres 5432; Konfiguration über `.env` (Vorlage `.env.example`).
- Logging: Standardbibliothek `logging`, Level INFO, strukturiert (`key=value`), ohne Personendaten.
