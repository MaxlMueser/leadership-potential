---
name: leakage-guard
description: Leakage-freie Vorverarbeitung, Splits und Augmentation. Use when writing or changing imputation, encoding, scaling, sampling, synthetic augmentation, splits or anything that fits on data.
paths:
  - "src/lp/features/**"
  - "src/lp/training/**"
  - "src/lp/synth/**"
  - "notebooks/**"
user-invocable: false
---

# Leakage Guard

**Leakage** heißt: Information aus Validierungs- oder Testdaten erreicht das Training. Es bläht Metriken auf und macht die Evaluation der Thesis wertlos. Jede Komponente, die aus Daten lernt, ist eine **fit-Komponente**.

## Regeln
1. Jede fit-Komponente ist ein Schritt in einer `imblearn.pipeline.Pipeline`; die CV fittet die gesamte Pipeline pro Fold.
2. Reihenfolge: `Imputation → Sampler/Synthesizer → Encoding → Skalierung → Modell`. Sampler laufen nur in `fit` (imblearn-Semantik).
3. Der Hold-out wird in `lp.training.split` einmalig abgetrennt; nur `lp.training.final` liest ihn.
4. HPO, Schwellenwertwahl, Kalibrierung und Feature-Auswahl nutzen nur Trainingsdaten bzw. innere Folds.
5. `TargetEncoder` nur innerhalb der Pipeline (sein `fit_transform` nutzt internes Cross-Fitting).
6. Merkmale, die zeitlich nach dem Label-Zeitpunkt oder im Label-Prozess entstehen, sind in `configs/datasets/*.yaml` mit `leakage_risk: true` markiert und laufen als Ablation mit und ohne.
7. Dataset-weite Operationen vor dem Split sind auf zustandslose Bereinigung beschränkt (Umbenennen, Typen, Dubletten, Schreibweisen).

## Muster
```python
pipe = Pipeline([
    ("impute", build_imputer(cfg)),          # fit nur auf Trainingsfold
    ("augment", SyntheticOversampler(cfg)),  # optional, nur in fit
    ("encode", build_encoder(schema, cfg)),
    ("model", model),
])
scores = cross_validate(pipe, X_train, y_train, cv=outer_cv)  # Pipeline wird pro Fold gefittet
```

## Pflicht-Tests für jede neue fit-Komponente
- Gefittete Statistiken ändern sich nicht, wenn man die Testdaten verändert.
- Hold-out-Indizes erscheinen in keinem inneren oder äußeren Trainingsfold.
- Bei festem Seed sind zwei Läufe identisch.
