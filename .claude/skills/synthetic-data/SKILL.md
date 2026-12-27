---
name: synthetic-data
description: GAN-basierte Augmentation (CTGAN) und Gaussian-Copula-Baseline innerhalb der CV sowie Bewertung von Fidelity, Utility und Privacy. Use when working on src/lp/synth or synthetic-data experiments.
paths:
  - "src/lp/synth/**"
user-invocable: false
---

# Synthetic Data

## Architektur
- Protokoll `Synthesizer` (`fit(df, metadata) -> self`, `sample(n, conditions=None) -> DataFrame`); Adapter `CTGANSynthesizerAdapter`, `CopulaSynthesizerAdapter`. Bibliotheken (sdv oder synthcity) nur in den Adaptern importieren.
- `SyntheticOversampler` ist ein imblearn-Sampler (`fit_resample`): fittet den Synthesizer auf dem übergebenen Trainingsfold, erzeugt Fälle der Minderheitsklasse bis `target_ratio`, hängt sie an. So läuft Augmentation automatisch nur im Training.
- Eingabe für den Synthesizer: imputierte, noch nicht kodierte Daten mit Kategorien als `category`.

## Bewertung (Test immer auf realen Daten)
- **Fidelity:** KS-Statistik je numerischem Merkmal, Total-Variation-Distanz je kategorialem Merkmal, Frobenius-Norm der Differenz der Korrelationsmatrizen; optional SDMetrics-Quality-Report.
- **Utility:** TRTR (Train Real, Test Real), TSTR (Train Synthetic, Test Real), TRTR+Augmentation; Metrik PR-AUC und AUROC.
- **Privacy:** Distance to Closest Record synthetisch→Training im Vergleich zu Hold-out→Training (synthetische Fälle sollen nicht näher liegen als echte unbekannte); Membership-Inference-Abschätzung per Distanzschwelle.

## Praxis
- Auf Dummy-Daten nur Funktionstest; Aussagen zu FF3 erst auf dem echten Datensatz.
- Epochen und GPU aus Config; quick-Modus mit 50 Epochen.
- Lizenz: sdv/ctgan unter Business Source License (Forschung erlaubt); Wechsel auf synthcity (Apache-2.0) ist ein Adapter-Tausch.
