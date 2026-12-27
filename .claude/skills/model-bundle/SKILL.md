---
name: model-bundle
description: Vertrag des Model Bundles zwischen Colab-Training und FastAPI-Backend – Inhalt, metadata.json, Versionsprüfung, Laden. Use when exporting or loading models or changing what the backend expects from a model.
paths:
  - "src/lp/bundle/**"
  - "src/lp/api/**"
  - "src/lp/training/final.py"
user-invocable: false
---

# Model Bundle

## Inhalt `model_bundle_<YYYYMMDD>_<modell>/`
| Datei | Inhalt |
|---|---|
| `pipeline.joblib` | gefittete Pipeline inkl. Vorverarbeitung und kalibriertem Modell |
| `explainer.joblib` | SHAP-Explainer des Basismodells bzw. Hintergrundstichprobe |
| `metadata.json` | siehe unten |
| `feature_mapping.json` | transformierte Spalte → Ursprungsmerkmal |
| `metrics.json` | Out-of-Fold- und Hold-out-Kennzahlen mit KI |
| `model_card.md` | Zweck, Daten, Grenzen, Fairness |

`metadata.json`: `model_name, model_version, created_at, git_commit, dataset_name, dataset_hash, is_dummy, input_schema{columns:[{name,dtype,role,allowed}]}, threshold, label_definition, package_versions{python, scikit-learn, imbalanced-learn, xgboost, lightgbm, catboost, shap, lp}`.

## Laden (`lp.bundle.load`)
1. `metadata.json` lesen, `package_versions` mit der Laufzeit vergleichen; Abweichung bei Major/Minor → `BundleVersionError` mit Liste der Unterschiede.
2. `pipeline.joblib` und `explainer.joblib` laden (nur aus `MODEL_DIR`).
3. Schema aus `input_schema` bauen und für Upload-Validierung bereitstellen.

## Ohne Bundle
`lp.bundle.load` liefert `None`, wenn `MODEL_DIR` leer ist; das Backend startet trotzdem. Bundles mit `is_dummy=true` werden nur bei `ALLOW_DUMMY_MODEL=true` geladen.

## Tests
Roundtrip export → load → identische `predict_proba`; Versionsabweichung erzeugt `BundleVersionError`; fehlende Datei erzeugt verständliche Meldung.
