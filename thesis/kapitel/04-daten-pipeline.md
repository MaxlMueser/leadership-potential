# Datengrundlage und Machine-Learning-Pipeline

{{OFFEN: Überleitung, die Ziel und Aufbau des Kapitels nennt}}

## Datenquellen, Datenschutz und Zielvariable

<!-- abschnitt: 4.1 | seiten: 2 | status: offen | wartet-auf: datensatz -->
<!-- Inhalt: Herkunft, Umfang, Rechtsgrundlage, Zuordnung Vorgabe zu Spalte, Begründung der Zielvariable
     Quellen: @gebru2021datasheets, @silzer2009pearls
     Belege: docs/datenrestriktionen.md, Abschnitt 5; docs/datasheet_*.md -->

{{OFFEN: noch nicht geschrieben}}

## Explorative Datenanalyse und Datenqualität

<!-- abschnitt: 4.2 | seiten: 2 | status: offen | wartet-auf: datensatz -->
<!-- Inhalt: Fehlwerte, Verteilungen, Klassenverhältnis, Auffälligkeiten
     Quellen: @rubin1976inference
     Belege: reports/data_profile_*.json; EDA-Bericht -->

{{OFFEN: noch nicht geschrieben}}

## Datenbereinigung und Imputation

<!-- abschnitt: 4.3 | seiten: 2 | status: offen | wartet-auf: Phase 2; Zahlen: datensatz -->
<!-- Inhalt: Regeln der Bereinigung, Imputationsvarianten, Leakage-Schutz
     Quellen: @stekhoven2012missforest, @vanbuuren2011mice, @kaufman2012leakage
     Belege: src/lp/data/; src/lp/features/ -->

{{OFFEN: noch nicht geschrieben}}

## Feature Engineering und Encoding

<!-- abschnitt: 4.4 | seiten: 2 | status: offen | wartet-auf: Phase 2; Zahlen: datensatz -->
<!-- Inhalt: Feature-Auswahl nach Restriktion, Encoding je Skalenniveau, Ausschluss sensibler Merkmale
     Quellen: @pargent2022regularized
     Belege: src/lp/features/; configs/datasets/ -->

{{OFFEN: noch nicht geschrieben}}

## Synthetische Datenaugmentation mit CTGAN

<!-- abschnitt: 4.5 | seiten: 2 | status: offen | wartet-auf: Phase 7; Zahlen: datensatz -->
<!-- Inhalt: Aufbau des Samplers, Position in der Pipeline, Prüfplan Fidelity, Utility, Privacy
     Quellen: @xu2019modeling, @patki2016synthetic, @stadler2022synthetic, @esteban2017real
     Belege: src/lp/synth/ -->

{{OFFEN: noch nicht geschrieben}}

## Modelltraining, Hyperparameteroptimierung und Experimentdesign

<!-- abschnitt: 4.6 | seiten: 4 | status: offen | wartet-auf: Phase 4; Zahlen: datensatz -->
<!-- Inhalt: Modelle und Baseline, Nested CV, Suchräume, Statistik, Entscheidungsregel vor dem Lauf
     Quellen: @cawley2010over, @varma2006bias, @akiba2019optuna, @delong1988comparing
     Belege: configs/experiment.yaml; src/lp/training/ -->

{{OFFEN: noch nicht geschrieben}}

<!-- Der letzte Absatz des Kapitels ist ein kurzes Zwischenfazit ohne eigene Überschrift. -->
