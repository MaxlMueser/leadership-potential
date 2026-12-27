---
name: experiment-protocol
description: Protokoll für Modellvergleich, Nested CV, Optuna-HPO, Metriken, statistische Tests, Fairness und Ergebnisablage. Use when building or changing training, evaluation, reporting or experiment configs.
paths:
  - "src/lp/training/**"
  - "src/lp/evaluation/**"
  - "configs/experiment.yaml"
user-invocable: false
---

# Experiment Protocol

## Design
- Hauptvergleich: Regel-Score, LogReg, Decision Tree, Random Forest, XGBoost, LightGBM, CatBoost, MLP bei fester Vorverarbeitung.
- Ablationen mit dem besten Modell: Imputation (simple, mice, missforest), Ungleichgewicht (none, class_weight, smote, ctgan, copula), HPO-Sampler (tpe, random), Leakage-Merkmale (mit, ohne).
- Nested CV: äußere Folds für die Schätzung, innere Folds für Optuna. Pro äußerem Fold und Modell eine Optuna-Studie in SQLite (`load_if_exists=True`), damit abgebrochene Colab-Läufe fortsetzen.
- Entscheidungsregel vorab festgelegt: Liegt das AUROC-KI eines interpretierbareren Modells mit dem besten überlappend und ist DeLong nicht signifikant, wird das interpretierbarere gewählt.

## Metriken (alle auf Out-of-Fold-Vorhersagen)
AUROC, PR-AUC, Brier, F1/Precision/Recall am Schwellenwert, Kalibrierungskurve; je Metrik Mittelwert ± SD über Folds und Bootstrap-95-%-KI.

## Statistik
- Paarweiser AUROC-Vergleich mit DeLong (gleiche Fälle), Holm-Korrektur über alle Vergleiche gegen das beste Modell.
- Effektgröße als ΔAUROC mit KI.

## Fairness
`fairlearn.metrics.MetricFrame` je sensiblem Merkmal: Selection Rate, TPR, FPR, Gruppengröße; Differenzen (Demographic Parity, Equal Opportunity). Gruppen mit n < 30 als unsicher kennzeichnen.

## Ergebnisablage (`reports/<run_id>/`)
```
config.yaml  run_meta.json  split.json
oof_predictions.parquet        # run, model, fold, idx, y_true, y_score
best_params.json  timings.json
metrics.json  metrics_table.csv  metrics_table.md
stats_delong.csv  fairness.csv
figures/roc.png  figures/pr.png  figures/calibration.png
```
Jede Zahl, die in die Thesis geht, stammt aus diesen Dateien.
