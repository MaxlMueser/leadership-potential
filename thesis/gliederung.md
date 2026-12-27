# Kapitelplan der Masterarbeit

Grundlage: Gliederung aus dem Exposé (`docs/expose.md`) und Richtlinien des Lehrstuhls. Umfang: rund 60 Textseiten. Änderungen an der Gliederung entscheidet der Nutzer mit der Betreuerin.

**Abhängigkeit:** `jetzt` = ohne Datensatz und Code schreibbar · `Phase n` = nach dieser Bauplan-Phase · `Zahlen: datensatz` = Methode vorher, Ergebnisse nach dem Datentor · `datensatz` = erst nach dem echten Lauf.

Den aktuellen Stand je Abschnitt zeigt `python thesis/tools/thesis.py status`. Er steht in den Kapiteldateien, nicht hier, damit es nur eine Quelle gibt.

## Empfohlene Schreibreihenfolge

1. 2.1 bis 2.5 (Literatur liegt im Dossier vor)
2. 3.1 bis 3.3 (Vorgaben liegen vor)
3. 1.1 bis 1.3 als Arbeitsfassung
4. 5.1 bis 5.5 und 4.3 bis 4.6 jeweils nach der passenden Bauplan-Phase
5. Nach dem Datentor: 4.1, 4.2
6. Nach dem echten Lauf: 6.1 bis 6.4, nach den Interviews 6.5
7. 7, 8, Endfassung von 1, Abstract

## 1 Einleitung (5 Seiten)

| Nr. | Abschnitt | Seiten | FF | Abhängigkeit | Inhalt | Kernquellen | Belege im Repo |
|---|---|---|---|---|---|---|---|
| 1.1 | Ausgangssituation und Problemstellung | 2 | – | jetzt | Personalwirtschaftliches Problem, Schwächen bisheriger Potenzialbeurteilung, Relevanz für Wirtschaftsinformatik; Problem präzise in einem Absatz | silzer2009pearls, tambe2019artificial, giermindl2022dark | docs/expose.md, Abschnitt 1 |
| 1.2 | Forschungsfragen und Zielsetzung | 1,5 | FF1–FF4 | jetzt | FF1 bis FF4 im Wortlaut des Exposés, Artefakt als Ziel, Abgrenzung | gregor2013positioning | docs/expose.md, Abschnitt 3 |
| 1.3 | Forschungsmethodik und Aufbau der Arbeit | 1,5 | – | jetzt | DSR nach Hevner und Peffers, CRISP-DM innerhalb der Entwurfsphase, FEDS für die Evaluation; Aufbau der Kapitel | hevner2004design, peffers2007design, schroer2021systematic, venable2016feds | docs/expose.md, Abschnitt 4 |

## 2 Theoretische Grundlagen und Forschungsstand (13 Seiten)

| Nr. | Abschnitt | Seiten | FF | Abhängigkeit | Inhalt | Kernquellen | Belege im Repo |
|---|---|---|---|---|---|---|---|
| 2.1 | Führungskompetenz, Führungspotenzial und Führungskräfteentwicklung | 3 | FF1 | jetzt | Begriffe trennen (Kompetenz, Leistung, Potenzial); Prädiktoren von Führungserfolg; Wirksamkeit von Entwicklung; Arbeitsdefinition festlegen | silzer2009pearls, dries2012identify, judge2002personality, hoffman2011great, day2014advances, lacerenza2017leadership, sackett2022revisiting | docs/literaturdossier.md |
| 2.2 | Künstliche Intelligenz in der Personalanalyse | 2 | FF1 | jetzt | People Analytics und algorithmisches HRM, Einsatzfelder, Forschungsstand | marler2017evidence, cheng2021critical, pan2023interdisciplinary, tambe2019artificial, ekuma2024artificial | docs/literaturdossier.md |
| 2.3 | Maschinelles Lernen für tabellarische Daten | (5) | | | Überleitung zu 2.3.1 bis 2.3.5 | | |
| 2.3.1 | Datenvorverarbeitung, Imputation und Encoding | 1 | FF2 | jetzt | Fehlmechanismen, MICE, MissForest, Target Encoding, Data Leakage | rubin1976inference, vanbuuren2011mice, stekhoven2012missforest, pargent2022regularized, kaufman2012leakage | docs/literaturdossier.md |
| 2.3.2 | Baumbasierte Ensembles und Vergleichsverfahren | 1 | FF2 | jetzt | Random Forest, Gradient Boosting, Einordnung gegenüber Deep Learning auf Tabellen | breiman2001random, chen2016xgboost, ke2017lightgbm, prokhorenkova2018catboost, grinsztajn2022tree | docs/literaturdossier.md |
| 2.3.3 | Hyperparameteroptimierung und Evaluationsmetriken | 1 | FF2 | jetzt | Nested CV gegen Selection Bias, Random Search und TPE, AUROC, PR-AUC, Kalibrierung | cawley2010over, varma2006bias, bergstra2012random, akiba2019optuna, fawcett2006introduction, saito2015precision, niculescumizil2005predicting | docs/literaturdossier.md |
| 2.3.4 | Erklärbarkeit mit SHAP | 1 | FF2, FF4 | jetzt | Shapley-Werte, TreeSHAP, Kritik, Gegenposition interpretierbare Modelle | lundberg2017unified, lundberg2020local, kumar2020problems, rudin2019stop, ribeiro2016should | docs/literaturdossier.md |
| 2.3.5 | Synthetische Daten mit GAN und CTGAN | 1 | FF3 | jetzt | GAN-Prinzip, CTGAN, Abgrenzung zu SMOTE, Datentreue und Privatsphäre | goodfellow2014generative, xu2019modeling, chawla2002smote, jordon2022synthetic, stadler2022synthetic | docs/literaturdossier.md |
| 2.4 | Grenzen der KI-gestützten Personal- und Führungskräfteanalyse | 2 | FF1 | jetzt | Kriterienproblem, Bias, Fairnessbegriffe und ihre Unvereinbarkeit, Akzeptanz, Mensch-KI-Interaktion | barocas2016data, kochling2020discriminated, kleinberg2017inherent, hardt2016equality, mehrabi2021survey, dietvorst2015algorithm, fugener2021will, newman2020eliminating | docs/literaturdossier.md |
| 2.5 | Systematische Literaturrecherche und Forschungslücke | 1 | FF1 | jetzt | Suchstrategie, Datenbanken, Trefferzahlen, Konzeptmatrix, Lücke | vombrocke2015standing, webster2002analyzing | docs/literaturdossier.md; Trefferzahlen aus eigener Suche |

## 3 Anforderungsanalyse (5 Seiten)

| Nr. | Abschnitt | Seiten | FF | Abhängigkeit | Inhalt | Kernquellen | Belege im Repo |
|---|---|---|---|---|---|---|---|
| 3.1 | Technische Anforderungen | 2 | FF1 | jetzt | Anforderungen der Betreuerin in Gruppen, Priorisierung, Tabelle mit R-IDs | – | docs/prototyp-vorgaben.md; docs/ui-vorgaben.md |
| 3.2 | Rechtliche und ethische Anforderungen | 2 | FF1 | jetzt | KI-VO (Hochrisiko, menschliche Aufsicht), DSGVO Art. 22, BetrVG, DIN 33430; aktuellen Rechtsstand prüfen | kivo2024, omnibus2026, dsgvo2016, eugh2023schufa, eugh2023hauptpersonalrat, betrvg, din33430 | docs/prototyp-vorgaben.md; Rechtstexte |
| 3.3 | Inhaltliche Anforderungen und Gestaltungsprinzipien | 1 | FF1 | jetzt | Kriterienkatalog, Dimensionen und Gewichte, Ableitung der Gestaltungsprinzipien, Antwort auf FF1 | gregor2013positioning, silzer2009pearls | docs/kriterienkatalog.md; .claude/rules/design-rules.md |

## 4 Datengrundlage und Machine-Learning-Pipeline (14 Seiten)

| Nr. | Abschnitt | Seiten | FF | Abhängigkeit | Inhalt | Kernquellen | Belege im Repo |
|---|---|---|---|---|---|---|---|
| 4.1 | Datenquellen, Datenschutz und Zielvariable | 2 | FF2 | datensatz | Herkunft, Umfang, Rechtsgrundlage, Zuordnung Vorgabe zu Spalte, Begründung der Zielvariable | gebru2021datasheets, silzer2009pearls | docs/datenrestriktionen.md, Abschnitt 5; docs/datasheet_*.md |
| 4.2 | Explorative Datenanalyse und Datenqualität | 2 | FF2 | datensatz | Fehlwerte, Verteilungen, Klassenverhältnis, Auffälligkeiten | rubin1976inference | reports/data_profile_*.json; EDA-Bericht |
| 4.3 | Datenbereinigung und Imputation | 2 | FF2 | Phase 2; Zahlen: datensatz | Regeln der Bereinigung, Imputationsvarianten, Leakage-Schutz | stekhoven2012missforest, vanbuuren2011mice, kaufman2012leakage | src/lp/data/; src/lp/features/ |
| 4.4 | Feature Engineering und Encoding | 2 | FF2 | Phase 2; Zahlen: datensatz | Feature-Auswahl nach Restriktion, Encoding je Skalenniveau, Ausschluss sensibler Merkmale | pargent2022regularized | src/lp/features/; configs/datasets/ |
| 4.5 | Synthetische Datenaugmentation mit CTGAN | 2 | FF3 | Phase 7; Zahlen: datensatz | Aufbau des Samplers, Position in der Pipeline, Prüfplan Fidelity, Utility, Privacy | xu2019modeling, patki2016synthetic, stadler2022synthetic, esteban2017real | src/lp/synth/ |
| 4.6 | Modelltraining, Hyperparameteroptimierung und Experimentdesign | 4 | FF2, FF3 | Phase 4; Zahlen: datensatz | Modelle und Baseline, Nested CV, Suchräume, Statistik, Entscheidungsregel vor dem Lauf | cawley2010over, varma2006bias, akiba2019optuna, delong1988comparing | configs/experiment.yaml; src/lp/training/ |

## 5 Konzeption und Implementierung des Prototyps (9 Seiten)

| Nr. | Abschnitt | Seiten | FF | Abhängigkeit | Inhalt | Kernquellen | Belege im Repo |
|---|---|---|---|---|---|---|---|
| 5.1 | Systemarchitektur und Reifegradmodell | 2 | FF4 | Phase 1, 10 | Schichten, Model Bundle, Reifegrade 1 bis 4, Architekturabbildung | hevner2004design | .claude/rules/design-rules.md; src/lp/ |
| 5.2 | Soll-Ist-Abgleich, Matching-Score und Ranking | 2 | FF4 | Phase 3A | Formel, Normierung, Abdeckung, Ampel, Rechenbeispiel, Annahmen offen benennen | – | docs/kriterienkatalog.md; configs/criteria.yaml; src/lp/scoring/ |
| 5.3 | Integration der Potenzialprognose und SHAP-Erklärungen | 2 | FF4 | Phase 6, 8, 10 | Trennung von Prognose und Regel-Score, lokale Erklärung, Aggregation auf Ursprungsmerkmale | lundberg2020local, langer2023introducing | src/lp/explain/; src/lp/bundle/ |
| 5.4 | Entwicklungsempfehlungen und Maßnahmenverwaltung | 1,5 | FF4 | Phase 10 | Lückenanalyse, Zuordnung von Maßnahmen, Roadmap, Schulungssuche | lacerenza2017leadership | src/lp/scoring/; docs/ui-vorgaben.md |
| 5.5 | Benutzeroberfläche und Compliance-Funktionen | 1,5 | FF4 | Phase 11 | Drei Kernansichten, Rollen, Kennzeichnung, Übersteuerung, Audit-Log | kivo2024, fugener2021will | src/lp/ui/; thesis/abbildungen/ |

## 6 Evaluation (8 Seiten)

| Nr. | Abschnitt | Seiten | FF | Abhängigkeit | Inhalt | Kernquellen | Belege im Repo |
|---|---|---|---|---|---|---|---|
| 6.1 | Modellvergleich und Ablationen | 2,5 | FF2 | datensatz | Ergebnistabelle mit KI, ROC und PR, DeLong mit Holm, Ablationen, Regel-Score als Vergleich, Antwort auf FF2 | delong1988comparing, saito2015precision | reports/<run_id>/ |
| 6.2 | Erklärbarkeitsanalyse | 1,5 | FF2, FF4 | datensatz | Globale und lokale Beiträge, Stabilität über Folds, Plausibilität gegen Theorie | lundberg2020local, kumar2020problems | reports/<run_id>/ |
| 6.3 | Fairness-Audit | 1 | FF4 | datensatz | Gruppengrößen, Selection Rate, TPR-Differenz, Grenzen kleiner Gruppen | hardt2016equality, mehrabi2021survey | reports/<run_id>/fairness.csv |
| 6.4 | Effekt synthetischer Daten | 1,5 | FF3 | datensatz | TRTR gegen Augmentation und SMOTE, Fidelity, Privacy, Antwort auf FF3 | xu2019modeling, stadler2022synthetic | reports/<run_id>/ |
| 6.5 | Expertenevaluation | 1,5 | FF4 | Prototyp und Interviews | Leitfaden, fünf bis acht Fachleute, Codierung, Befunde, Erfüllung der R-IDs, Antwort auf FF4 | venable2016feds, kuckartz2022qualitative | Interviewauswertung; docs/prototyp-vorgaben.md |

## 7 Diskussion und Limitationen (4 Seiten)

| Nr. | Abschnitt | Seiten | FF | Abhängigkeit | Inhalt | Kernquellen | Belege im Repo |
|---|---|---|---|---|---|---|---|
| 7.1 | Interpretation der Ergebnisse und Gestaltungswissen | 2,5 | FF1–FF4 | datensatz | Befunde gegen Forschungsstand, Gestaltungsprinzipien überarbeiten, Beitrag, Implikationen | gregor2013positioning | Kapitel 2 und 6 |
| 7.2 | Limitationen | 1,5 | – | datensatz | Label als Proxy, Datenlücken gegenüber den Vorgaben, Übertragbarkeit, Annahmen des Scores | rudin2019stop, raghavan2020mitigating | docs/datenrestriktionen.md; Berichte des ml-auditor |

## 8 Fazit und Ausblick (2 Seiten)

| Nr. | Abschnitt | Seiten | FF | Abhängigkeit | Inhalt | Kernquellen | Belege im Repo |
|---|---|---|---|---|---|---|---|
| 8 | Fazit und Ausblick | 2 | FF1–FF4 | datensatz | Kurze Antwort je Forschungsfrage, Beitrag, nächste Schritte; nichts Neues einführen | – | Kapitel 3 bis 7 |

## Rahmenteile

| Teil | Datei | Vorgabe |
|---|---|---|
| Deckblatt | in Word, Vorlage der Fakultät | – |
| Abstract | `kapitel/00-abstract.md` | rund eine halbe Seite: Problem, Methode, Ergebnisse; mindestens drei Schlüsselwörter; zuletzt schreiben |
| Anhang | `kapitel/09-anhang.md` | A, B, C …; Leitfaden, Anforderungstabelle, KI-Protokoll, Zuordnungstabelle |
| Literaturverzeichnis | automatisch aus `literatur.bib` | APA 7 |
| Selbstständigkeitserklärung | Vorlage der Fakultät, unterschrieben in die PDF | – |
| Erklärung zur KI-Nutzung | aus `ki-nutzung.md` | – |
