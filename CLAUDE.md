# Masterarbeit: KI-gestützte Kompetenzanalyse künftiger Führungskräfte

Masterarbeit in Wirtschaftsinformatik, Universität Leipzig, Professur Informationsmanagement. Dieses Repository enthält beides: den **Prototyp** und den **Text der Arbeit**. Der Text beschreibt, begründet und evaluiert den Prototyp; keines von beiden ist ohne das andere fertig.

## Ziel

Ein Werkzeug, das interne Beschäftigte auf ihr Führungspotenzial hin einschätzt, die Einschätzung erklärt und Entwicklungsmaßnahmen ableitet. Die Entscheidung trifft immer ein Mensch.

- **Reifegrad 1–3:** regelbasierter Soll-Ist-Abgleich mit Suchprofil, Matching-Score, Gesamtscore nach den Gewichten der Betreuerin, Ranking mit Ampel.
- **Reifegrad 4:** ML-Potenzialprognose mit SHAP-Erklärung und Lückenanalyse.

**Forschungsfragen** (Wortlaut in `docs/expose.md`):
- FF1: Welche Anforderungen und Gestaltungsprinzipien gelten für ein solches System?
- FF2: Welche ML-Pipeline prognostiziert am besten, verglichen mit Regel-Score und interpretierbaren Modellen?
- FF3: Was bringt Augmentation mit CTGAN gegenüber realen Daten und SMOTE, bei welcher Datentreue und welchem Datenschutz?
- FF4: Wie lassen sich Prognose, Erklärung und Soll-Ist-Abgleich in einem Prototyp verbinden, und wie beurteilen Fachleute ihn?

**Methode:** Design Science Research (Hevner et al. 2004; Peffers et al. 2007), CRISP-DM innerhalb der Entwurfsphase, FEDS (Venable et al. 2016) für die Evaluation.

## Stand der Daten

**Datensatz: keiner.** Die Betreuerin liefert ihn später. Bis dahin:
- Baue alles datensatzunabhängig gegen die kanonischen Felder und teste mit Dummy-Daten (`is_dummy=true`, Zufallslabel).
- Nimm keinen Ersatzdatensatz aus dem Internet und rate keine Spaltennamen.
- Volles Experiment, EDA und Ergebniskapitel warten auf das **Datentor** (`/onboard-dataset <name>`).

## Vorgaben der Betreuerin (verbindlich, werden beim Start geladen)

- Anforderungen R1–R54: @docs/prototyp-vorgaben.md
- Kriterien, Gewichte, Score-Berechnung: @docs/kriterienkatalog.md
- Oberfläche und Design: @docs/ui-vorgaben.md
- Umgang mit Daten und Variablen: @docs/datenrestriktionen.md

So arbeitest du damit:
- **Berechnungslogik, Frontend und Backend** gelten unabhängig vom Datensatz. Gewichte (30/20/15/15/10/10), Formel und Ampelgrenzen änderst du nie von dir aus; sie stehen in `configs/criteria.yaml`, nicht im Code.
- **Variablen** nutzt das Modell nur, wenn sie im Datensatz vorhanden sind. Fehlt eine, suchst du den nächstliegenden Proxy, benennst ihn oder lässt die Dimension leer; die Abdeckung wird angezeigt. Nichts erfinden.
- Eine fehlende Spalte ist kein Grund, eine Funktion in Frontend oder Backend wegzulassen. Dafür gibt es Anwendungsdaten und gekennzeichnete Demodaten.
- Nenne in Plan, Tests, Commits und Decision Records die betroffenen R-IDs.
- Ist eine Anforderung unerfüllbar oder widersprüchlich, melde sie mit ID und warte auf Entscheidung.

## Repository-Struktur

```
CLAUDE.md               diese Datei
.claude/                agents/, skills/, rules/, hooks/, settings.json
docs/                   Kontext und Projektdokumentation
  prototyp-vorgaben.md    R1–R54 (geladen)
  kriterienkatalog.md     Dimensionen, Gewichte, Formel, Rechenbeispiele (geladen)
  ui-vorgaben.md          Seiten, Farben, Texte (geladen)
  datenrestriktionen.md   Datenregeln, Wunschschema, Zuordnung, Datentor (geladen)
  bauplan.md              Phasen, Prompts, Abnahmekriterien
  expose.md               Forschungsfragen, Methode, Argumentation
  literaturdossier.md     geprüfte Kernaussagen der Literatur
  progress.md             aktueller Stand (entsteht durch /handoff)
thesis/                 Text der Masterarbeit
  gliederung.md           Kapitelplan: Seiten, Forschungsfrage, Abhängigkeit, Belege
  schreibrichtlinien.md   Regeln des Lehrstuhls
  kapitel/00…09-*.md      ein File je Kapitel, Status je Abschnitt im Kommentar
  literatur.bib, apa.csl  Quellen und Zitierstil
  entscheidungen/         Decision Records, Rohstoff für Kapitel 3–5 und 7.2
  abbildungen/            Diagramme und Screenshots
  ki-nutzung.md           Genehmigung und Protokoll der KI-Nutzung
  tools/thesis.py         status, check, build (Word)
src/lp/                 Python-Paket (entsteht ab Phase 0)
  datasets/ data/ features/       Schema, Adapter, Dummy-Daten, Vorverarbeitung
  models/ training/ evaluation/   Modell-Zoo, Nested CV, Metriken, Tests
  explain/ synth/ bundle/         SHAP, CTGAN, Export des Modells
  scoring/ training_search/ demo/ Gesamtscore, Matching, Lücken, Schulungen, Demodaten
  api/ ui/                        FastAPI, Streamlit
configs/                canonical_schema.yaml, criteria.yaml, experiment.yaml, datasets/
notebooks/              01_training.ipynb, dünne Steuerung für Colab oder Uni-Jupyter
tests/                  Unit-, API- und UI-Tests, fixtures/
data/                   raw/ (gesperrt, nicht im Git), dummy/ (versioniert)
reports/<run_id>/       Ergebnisse je Lauf
models/active/          freigegebenes Model Bundle
```

**Architektur in einem Satz:** `src/lp/` enthält die Logik → das Notebook trainiert und exportiert ein **Model Bundle** → FastAPI lädt es und bewertet Uploads → Streamlit zeigt die Ergebnisse über die API. Ohne Bundle laufen Regel-Score, Ampel, Lücken und Maßnahmen trotzdem.

## Scoring in Kurzform

- Gesamtscore 0–100 aus sechs Dimensionen, jede auf 0–1 normiert. Er wird nach `kriterienkatalog.md` berechnet; die Rechenbeispiele dort sind Unit-Tests.
- Ampel: 0–59 rot, 60–84 gelb, 85–100 grün. Unter 50 % Abdeckung „nicht bewertbar“.
- Regel-Score und ML-Prognose sind zwei getrennte Werte und werden nebeneinander gezeigt. „my Voice“ ändert den Gesamtscore, nie die Prognose.
- Sensible Merkmale sind nie Modell-Input, nur Fairness-Audit. Das System lernt nicht selbständig nach.

## Arbeitsweise

Beginne jede Sitzung mit `docs/progress.md` (falls vorhanden); `/workflows` zeigt alle Befehle und den nächsten Schritt.

**Prototyp**
1. `/implement-phase <n>`: Plan vorlegen, Freigabe abwarten, umsetzen, prüfen, Decision Record schreiben.
2. Reihenfolge ohne Datensatz: 0 → 1 → 3A → 10 → 11 → 2 → 3B → 4–9; nach dem Datentor das volle Experiment, danach 12 und 13.
3. Prüfung: `code-reviewer` vor Commits, `qa-tester` nach neuer Logik, `ml-auditor` bei ML-Code, `deep-researcher` bei offenen Fach- oder API-Fragen.

**Masterarbeit**
1. `/write-chapter <nr>`: Argumentationsplan, Freigabe, Entwurf durch `thesis-writer`, Prüfung durch `thesis-reviewer`, Protokoll.
2. Sofort schreibbar sind Kapitel 2, 3 und 1 (Arbeitsfassung). Kapitel 4 und 5 folgen den Phasen, 6 bis 8 dem echten Lauf.
3. Nach jeder Phase nennst du die Abschnitte, die sie betrifft. Jede wesentliche Entscheidung landet in `thesis/entscheidungen/`, solange die Begründung frisch ist.
4. Du entwirfst, der Nutzer überarbeitet und verantwortet. Überarbeiteten Text änderst du nur auf Anweisung.

## Regeln, die immer gelten

- **Zahlen** im Text stammen aus `reports/` oder `models/active/` eines echten Laufs. Dummy-Läufe sind Funktionstests, keine Ergebnisse. Fehlt die Zahl, steht `{{ERGEBNIS: …}}`.
- **Quellen** stammen aus `thesis/literatur.bib`. Neue erst nach geprüfter DOI, nie aus dem Gedächtnis. Ungeprüfte Seitenzahl: `{{SEITE}}`.
- **KI-Nutzung** für den Text wird in `thesis/ki-nutzung.md` protokolliert. Ist die Genehmigung dort offen, sind Entwürfe intern.
- **Leakage:** Jede Komponente mit `fit` lebt in der Pipeline und sieht nur Trainingsdaten.
- **Ehrlichkeit:** Negative Ergebnisse, Grenzen und nicht erfüllte Anforderungen werden benannt.
- Weitere Regeln laden aus `.claude/rules/`: Design, technische Defaults, Security, Code Style, Thesis.

## Befehle

`make test` · `make lint` · `make train-quick` · `make up` · `make down` · `make requirements` · `make thesis-check` · `make thesis-build`

Ohne `make`: `uv run pytest`, `uv run ruff check .`, `uv run python thesis/tools/thesis.py status|check|build`. Der Word-Build braucht pandoc.
