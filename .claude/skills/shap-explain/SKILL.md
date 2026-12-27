---
name: shap-explain
description: Konventionen für SHAP-Erklärungen (global, lokal, Aggregation, Stabilität, Beschriftung). Use when computing, plotting or displaying SHAP values in explain, API or UI code.
paths:
  - "src/lp/explain/**"
  - "src/lp/ui/**"
user-invocable: false
---

# SHAP Conventions

- Explainer: `TreeExplainer` für Baummodelle, `LinearExplainer` für LogReg; das MLP wird mit `KernelExplainer` nur auf einer Stichprobe (≤ 200 Zeilen) erklärt oder ausgelassen und das dokumentiert.
- Erklärt wird das **Basismodell vor der Kalibrierung**; Werte liegen im Log-Odds-Raum. Achsen und UI-Texte sagen das („Beitrag zur Log-Odds der Potenzialprognose“).
- Aggregation: Beiträge transformierter Spalten (One-Hot, Missing-Indikatoren) werden über `feature_mapping` zum Ursprungsmerkmal summiert. Die UI zeigt nur Ursprungsmerkmale mit fachlichem Namen aus `configs/criteria.yaml`.
- Prüfsumme: `base_value + sum(shap) ≈ model_output` (Toleranz 1e-4) als Test.
- Global: Beeswarm, Balken der mittleren |SHAP|, Dependence-Plots der Top 5.
- Stabilität: Spearman-Rangkorrelation der globalen Rangfolgen über die äußeren Folds; berichtet in `reports/<run_id>/shap_stability.csv`.
- Interpretation ist assoziativ: Texte lauten „trägt zur Prognose bei“, nie „verursacht“.
- Lokale Erklärung für die UI: `explain_person` liefert die Top 5 positiven und negativen Beiträge als `{merkmal, wert, beitrag}`.
