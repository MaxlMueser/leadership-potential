# Bauplan: Prototyp zur KI-gestützten Potenzialanalyse – Cloud-Notebook, Backend und Claude-Code-Prompts

Version 3 · Stand: 26.12.2026 · Bezug: Exposé (Fassung 7.12.2026), Technische Details, Kriterienkatalog, Prototyp-Vorgaben der Betreuerin

Änderungen in Version 3: Der Datensatz liegt noch nicht vor, deshalb nennt der Bauplan keinen bestimmten Datensatz mehr. Fast alles lässt sich vorab bauen; nur das vollständige Experiment wartet auf das **Datentor** (Abschnitt 3). Jede Phase liefert außerdem Text und Belege für die zugehörigen Kapitel der Masterarbeit (Abschnitt 13).

---

## 1 Gesamtbild in einem Satz

Claude Code schreibt den gesamten Code lokal in ein Git-Repository. Das **Notebook** in der Cloud installiert dieses Repository, trainiert und evaluiert die ML-Pipeline und exportiert ein **Model Bundle** (Datei-Paket). Das **Backend** lädt dieses Bundle beim Start und wendet es bei jedem Upload an.

```
 ┌────────────── Lokal (Claude Code) ──────────────┐        ┌───────────── Cloud-Notebook ─────────────┐
 │ Git-Repo leadership-potential/                  │  git   │ Colab / Uni-Jupyter                      │
 │  src/lp/  (Vorverarbeitung, Modelle, CV, SHAP,  │ ─────▶ │ 1. pip install git+https://…@<commit>    │
 │           CTGAN, Scoring, API, UI)              │  push  │ 2. Datensatz laden                       │
 │  notebooks/01_training.ipynb (dünn)             │        │ 3. lp.training.run(config)               │
 │  tests/                                         │        │ 4. Reports + model_bundle/ exportieren   │
 └─────────────────────────────────────────────────┘        └───────────────────┬──────────────────────┘
                                                                                │ model_bundle.zip
                                                                                ▼ (Download/Drive)
 ┌──────────────────────────── Prototyp (lokal per docker compose) ────────────────────────────────────┐
 │  Streamlit UI  ──HTTP──▶  FastAPI (lädt model_bundle/ beim Start)  ──▶  PostgreSQL                  │
 │  Upload CSV/XLSX          Validierung → predict_proba → SHAP → Regel-Score → Lücken → Speichern     │
 └─────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

**Warum nicht alles direkt im Notebook programmieren?** Aus drei Gründen:

1. Das Backend muss **genau dieselbe Vorverarbeitung** ausführen wie das Training. Eigene Transformer-Klassen werden beim Laden der gespeicherten Pipeline (joblib/pickle) über ihren Importpfad gesucht. Stehen sie nur im Notebook, kann das Backend das Modell nicht laden.
2. Code in einem Python-Paket lässt sich mit pytest testen (z. B. die Leakage-Tests).
3. Claude Code arbeitet am besten mit einem Repository und nicht mit Notebook-Zellen.

Das Notebook ist deshalb nur die **Steuerzentrale**: Konfiguration setzen, Pipeline aufrufen, Ergebnisse anzeigen und exportieren.

---

## 3 Datensatz und Datentor

**Aktueller Stand: kein Datensatz.** Die Betreuerin stellt ihn bereit. Regeln, Wunschschema und Datenanfrage stehen in `docs/datenrestriktionen.md`. 

### 3.1 Was vorher geht und was wartet

| Sofort möglich | Wartet auf den Datensatz |
|---|---|
| Projektgerüst, Schema, Dummy-Daten, Regel-Score mit Handrechnung | Zuordnung Vorgabe → Spalte, EDA |
| Backend und Frontend mit Demodaten, auch ohne aktives Modell | Trainierte Modelle und Model Bundle für die Demonstration |
| Pipeline, Nested CV, SHAP, CTGAN als getesteter Code auf Dummy-Daten | Alle Ergebnisse zu FF2 und FF3 |
| Kapitel 1 bis 3, Konzeptteile von Kapitel 4 und 5 | 4.1 (Daten), 4.2, 6, 7, 8 und das Abstract |

### 3.2 Reihenfolge ohne Datensatz

1. Phase 0 (Gerüst) → Phase 1 (Schema, Adapter-Basis, Dummy-Daten) → Phase 3A (Regel-Score).
2. Phase 10 (Backend) → Phase 11 (Frontend). Danach gibt es einen vorzeigbaren Prototyp der Reifegrade 1 bis 3, den du der Betreuerin zeigen kannst.
3. Phase 2 → 3B → 4 → 5 → 6 → 7 → 8 → 9, jeweils getestet auf Dummy-Daten.
4. **Datentor:** `/onboard-dataset <name>`, sobald der Datensatz da ist. Das geht jederzeit nach Phase 1.
5. Vollständiges Experiment, Bundle freigeben, Phase 12 und 13, Expertenevaluation.

Kommt der Datensatz früher, ziehst du Schritt 4 vor. Die Phasennummern bleiben gleich, damit Verweise stimmen.

### 3.3 Dummy-Daten sind kein Ersatz

Sie prüfen Software, nicht Hypothesen. Ihr Label ist zufällig; ein AUROC um 0,5 ist richtig. Kein Wert aus einem Lauf mit `is_dummy=true` kommt in die Arbeit. Dort steht bis zum echten Lauf ein Platzhalter `{{ERGEBNIS: …}}`.

---

## 4 Tech Stack

| Schicht | Werkzeug | Zweck |
|---|---|---|
| Umgebung | Python 3.12 lokal, **uv**; im Notebook `pip install` aus dem Repo | Gleiche Paketversionen in Notebook und Backend |
| Datenvalidierung | **pandera** | Datenvertrag für Training und Upload |
| Vorverarbeitung | **scikit-learn** (`Pipeline`, `ColumnTransformer`, `SimpleImputer`, `IterativeImputer`, `OneHotEncoder`, `OrdinalEncoder`, `TargetEncoder`) | Leakage-freie Vorverarbeitung; `TargetEncoder` nutzt Cross-Fitting ([scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.TargetEncoder.html)), `IterativeImputer` mit Random Forest entspricht MissForest ([scikit-learn](https://scikit-learn.org/stable/modules/impute.html)) |
| Ungleichgewicht | **imbalanced-learn** | SMOTE/SMOTENC nur im Training |
| Modelle | scikit-learn, **xgboost**, **lightgbm**, **catboost**, PyTorch + skorch (MLP) | Modellvergleich |
| HPO | **Optuna** | TPE vs. Random Search |
| Tracking | Optuna-Studie als SQLite-Datei + Ergebnistabellen (CSV); MLflow optional | Im Notebook genügt eine dateibasierte Protokollierung im Drive-Ordner |
| Evaluation | scikit-learn metrics, scipy, eigene DeLong-Implementierung, Bootstrap, **fairlearn** | AUROC, PR-AUC, Brier, KI, Fairness |
| Erklärbarkeit | **shap** | Global und lokal |
| Synthese | **sdv** (CTGAN, GaussianCopula) oder **synthcity**, **sdmetrics** | Augmentation und Bewertung; sdv/ctgan stehen unter der Business Source License, nicht-produktive Nutzung erlaubt ([SDV-Lizenz](https://github.com/sdv-dev/SDV/blob/main/LICENSE)); Apache-2.0-Alternative: [synthcity](https://github.com/vanderschaarlab/synthcity) |
| Modell-Export | **joblib** + `metadata.json` | Model Bundle |
| Backend | **FastAPI**, pydantic, SQLAlchemy 2, PostgreSQL (in Tests SQLite) | API, Jobs, Persistenz |
| Frontend | **Streamlit**, plotly | Prototyp-Oberfläche |
| Export | pandas/openpyxl, python-pptx, icalendar | XLSX, PPT, Kalendererinnerungen |
| Betrieb | Docker Compose, Makefile, pytest, ruff | Start mit einem Befehl, Tests |

---

## 5 Das Model Bundle: die Schnittstelle zwischen Notebook und Backend

Das Notebook exportiert einen Ordner, z. B. `model_bundle_2027-01-15_xgboost/`:

```
model_bundle_<datum>_<modell>/
├── pipeline.joblib        # komplette sklearn/imblearn-Pipeline: Imputation → Encoding → (kalibriertes) Modell
├── explainer.joblib       # SHAP-Explainer bzw. Hintergrunddaten (aggregiert, ohne Personendaten)
├── metadata.json          # siehe unten
├── feature_mapping.json   # transformierte Spalte → Ursprungsmerkmal (für SHAP-Aggregation)
├── metrics.json           # Out-of-Fold-Kennzahlen mit Konfidenzintervallen
└── model_card.md          # Zweck, Daten, Grenzen, Fairness-Ergebnisse
```

`metadata.json` enthält mindestens: `model_name`, `model_version`, `created_at`, `git_commit`, `dataset_name`, `dataset_hash`, `input_schema` (Spalten, Typen), `threshold`, `label_definition`, `package_versions` (python, scikit-learn, xgboost, lightgbm, catboost, shap, imbalanced-learn, lp).

**Wichtigster Fallstrick:** Mit joblib gespeicherte Modelle lassen sich nur zuverlässig laden, wenn dieselben Paketversionen installiert sind. Deshalb:

- im Repo `uv.lock` und eine daraus erzeugte `requirements.txt` mit festen Versionen führen;
- im Notebook genau diese `requirements.txt` installieren;
- im Backend beim Laden `package_versions` mit der installierten Umgebung vergleichen und bei Abweichung mit klarer Fehlermeldung abbrechen;
- im Notebook am Anfang `python --version` ausgeben. Weicht Colabs Python-Version von deiner lokalen ab, stell lokal auf dieselbe Version um.

Das Backend lädt das Bundle aus `models/active/` (Pfad per Umgebungsvariable `MODEL_DIR`). Ein neues Modell aktivierst du, indem du den Ordner austauschst und das Backend neu startest. Das ist für einen Prototyp ausreichend und gut dokumentierbar.

---

## 6 Datenfluss beim Upload

1. Streamlit-Upload (CSV/XLSX) → `POST /uploads`.
2. Validierung gegen `configs/canonical_schema.yaml` und, falls ein Modell aktiv ist, gegen `input_schema` aus `metadata.json` (pandera) → Fehlerbericht oder weiter.
3. Speichern der Datensätze in PostgreSQL, Job anlegen.
4. Hintergrundjob:
   1. `pipeline.predict_proba` → Potenzialwahrscheinlichkeit (entfällt ohne aktives Modell);
   2. lokale SHAP-Werte, auf Ursprungsmerkmale aggregiert;
   3. regelbasierter Kriterienscore und Ampel (0–59 / 60–84 / 85–100);
   4. Soll-Ist-Abgleich mit dem Suchprofil, Lückenanalyse, Maßnahmenvorschläge;
   5. Speichern mit `model_version`, Zeitstempel, Job-ID und Input-Hash.
5. Die UI fragt den Jobstatus ab und zeigt Ranking, Detailansicht und Maßnahmen.
6. Übersteuerung durch Menschen mit Begründung (Audit-Log); KI-Ausgaben sind gekennzeichnet.

Die Vorverarbeitung wird beim Upload **nie neu angepasst**. Sie ist Teil der gespeicherten Pipeline.

---

## 7 Experimentdesign im Notebook

Das Design ist ein Vorschlag, bis Zeilenzahl und Klassenverteilung bekannt sind. Nach dem Datentor wird es einmal festgelegt, als Decision Record dokumentiert und **danach nicht mehr an die Ergebnisse angepasst**.

- **Hold-out:** Ein stratifizierter Testsatz (20 %) wird vorab abgetrennt und erst ganz am Ende einmal verwendet. Bei wenigen positiven Fällen kann stattdessen nur Nested CV sinnvoll sein; das entscheidet der Nutzer am Datentor.
- **Auf den übrigen 80 %:** Nested CV (äußere 5 Folds, innere 3 Folds mit Optuna) für Modellvergleich und Ablationen.
- **Rechenzeit begrenzen:** Umfang der Optuna-Trials und CTGAN-Epochen in der Config. Für die Entwicklung gibt es einen Schalter `quick: true` (kleine Stichprobe, 5 Trials).
- **Colab-Abbrüche abfangen:** Optuna-Studien in einer SQLite-Datei im Drive speichern (`storage="sqlite:///…/study.db"`, `load_if_exists=True`), damit abgebrochene Läufe fortgesetzt werden können; Zwischenergebnisse je Fold sofort speichern.
- **Ablationen:** Imputation (simple/MICE/MissForest-Variante), Ungleichgewicht (keine/Gewichte/SMOTE/CTGAN/Copula), HPO (TPE/Random), Leakage-Ablation (mit und ohne Merkmale der Rolle `leakage`, falls vorhanden).
- **Final:** Bestes Modell auf allen 80 % tunen und fitten, kalibrieren, auf dem Hold-out bewerten und als Bundle exportieren.

---

## 8 Repository-Struktur

Maßgeblich und kommentiert steht die Struktur in `CLAUDE.md`. Module unter `src/lp/`:

```
src/lp/
├── datasets/        # base.py (Adapter), canonical.py, dummy.py, profile.py
├── schema.py        # pandera-Schema aus YAML
├── data/            # clean.py, eda.py
├── features/        # preprocess.py
├── models/          # zoo.py
├── training/        # split.py, nested_cv.py, hpo.py, final.py, run.py, compare.py
├── evaluation/      # metrics.py, delong.py, bootstrap.py, calibration.py, fairness.py, report.py
├── explain/         # shap_utils.py
├── synth/           # base.py, ctgan.py, copula.py, sampler.py, fidelity.py, utility.py, privacy.py
├── bundle/          # export.py, load.py (Versionsprüfung), check.py
├── scoring/         # rule_based.py, matching.py, gap_analysis.py, recommendations.py
├── demo/            # seed.py (gekennzeichnete Demodaten)
├── training_search/ # Phase 13
├── api/             # FastAPI
└── ui/              # Streamlit
```

---

## 9 `CLAUDE.md`

Die `CLAUDE.md` liegt im Wurzelverzeichnis des Setups. Sie beschreibt Ziel, Repository-Struktur und Arbeitsweise und bindet die Vorgaben der Betreuerin beim Start ein. Hier steht keine zweite Fassung, damit beide nicht auseinanderlaufen.

---

## 10 Nächste Schritte

1. **Datenanfrage an die Betreuerin** mit dem Wunschschema aus `docs/datenrestriktionen.md`, Abschnitte 3 und 4. Wichtigste Frage: Gibt es eine Zielvariable?
2. **KI-Nutzung schriftlich klären:** In welchem Umfang sind KI-Entwürfe für den Text zulässig (`thesis/ki-nutzung.md`)?
3. **Konten einrichten:** GitHub (privates Repo), Google Colab; parallel Zugang zum Uni-Jupyter beantragen.
4. **Claude Code installieren**, das Setup in den leeren Repo-Ordner kopieren und starten.
5. **Phasen in der Reihenfolge aus Abschnitt 3.2 abarbeiten:** nach jeder Phase Tests grün, Commit, Push.
6. **Parallel schreiben:** mit `/write-chapter 2.1` beginnen, danach Kapitel 3 und 1 (Abschnitt 13).
7. **Sobald der Datensatz da ist:** nach `data/raw/<name>/` legen und `/onboard-dataset <name>` starten. Claude Code hat auf den Ordner bewusst keinen Zugriff.

Setze mit der Betreuerin einen Termin, bis zu dem der Datensatz vorliegen muss. Die Bearbeitungszeit läuft ab der Themenausgabe, und Kapitel 6 hängt vollständig daran.

---

## 11 Claude-Code-Prompts

Allgemein: ein Prompt pro Phase. Bei großen Phasen zuerst „Erstelle zuerst nur einen Plan, noch keinen Code“ voranstellen. Am bequemsten startest du jede Phase mit `/implement-phase <n>`. `docs/` enthält `prototyp-vorgaben.md`, `datenrestriktionen.md`, `ui-vorgaben.md` und `kriterienkatalog.md`; Claude Code liest sie über `CLAUDE.md` bei jedem Start ein. Die IDs in eckigen Klammern verweisen auf `prototyp-vorgaben.md`.

### Phase 0 – Projegit remote add origin https://github.com/MaxlMueser/leadership-potential.gitktgerüst und GitHub-Anbindung

**Schritt 0a – manuell, vor Claude Code (einmalig):**

1. Auf GitHub ein neues Repository `leadership-potential` anlegen: **Private**, ohne README, ohne `.gitignore`, ohne Lizenz (sonst Konflikt beim ersten Push).
2. Lokal den Projektordner anlegen, das Claude-Code-Setup hineinkopieren (`CLAUDE.md`, `.claude/`) dazu die Ordner `docs/` und `thesis/`.
3. Git initialisieren und verbinden (PowerShell oder Git Bash):
   ```bash
   git init
   git branch -M main
   git remote add origin https://github.com/<user>/leadership-potential.git
   ```
4. Anmeldung: Unter Windows öffnet der Git Credential Manager beim ersten Push den Browser. Alternativ vorher `gh auth login` mit der GitHub CLI.
5. Einen Fine-grained Personal Access Token für Colab anlegen (GitHub → Settings → Developer settings): nur dieses Repository, nur „Contents: Read“, Ablaufdatum setzen. In Colab im Schlüssel-Symbol (Secrets) als `GH_TOKEN` speichern. Tokens nie in Notebook-Zellen oder Dateien schreiben.

**Schritt 0b – Prompt für Claude Code:**
```
Lies CLAUDE.md. Lege das Projektgerüst gemäß der Struktur in CLAUDE.md an: uv-Projekt
(Python 3.12) mit festen Versionen für pandas, pandera, scikit-learn, imbalanced-learn,
xgboost, lightgbm, catboost, torch, skorch, optuna, shap, fairlearn, sdv, sdmetrics, joblib,
fastapi, uvicorn, sqlalchemy, psycopg, streamlit, plotly, httpx, openpyxl, python-pptx,
icalendar, pytest, ruff, pip-audit. Erzeuge zusätzlich requirements.txt aus dem Lockfile
(make target `requirements`). uv.lock wird committet.
Makefile mit test, lint, train-quick, up, down, requirements, check-commit, thesis-check,
thesis-build (rufen thesis/tools/thesis.py auf). Vorhandene Ordner docs/, thesis/ und
.claude/ unverändert lassen.

.gitignore mindestens mit: .venv/, __pycache__/, *.pyc, .pytest_cache/, .ruff_cache/,
.ipynb_checkpoints/, data/raw/, data/processed/, data/interim/, /models/ (mit
führendem Slash, sonst wird auch src/lp/models/ ignoriert), model_bundle/,
*.joblib, *.zip, *.db, mlruns/, .env, .env.* mit Ausnahme !.env.example, reports/tmp/.
data/dummy/ bleibt versioniert (nur technische Dummy-Daten, is_dummy=true).
thesis/build/ wird ignoriert, der übrige Ordner thesis/ wird versioniert.
.gitattributes mit `* text=auto eol=lf` und `*.ipynb` als Text, damit Windows-
Zeilenenden keine Diffs erzeugen.

Lege notebooks/01_training.ipynb als Gerüst mit genau zwei Zellen an:
(1) Python-Version ausgeben, Drive mounten;
(2) Installation des Pakets aus dem privaten Repo zu einem festen Commit:
    from google.colab import userdata
    tok = userdata.get("GH_TOKEN")
    REPO_COMMIT = "<commit-hash>"   # aus `git log --oneline -1`
    !pip install -q "git+https://{tok}@github.com/<user>/leadership-potential.git@{REPO_COMMIT}"
    import lp; print(lp.__version__)
Der Token darf nie ausgegeben oder geloggt werden. Weitere Zellen folgen in Phase 9.

Schreibe docs/git-workflow.md: ein Branch pro Phase (phase-<n>-<thema>), Conventional
Commits mit [R-ID], Push erst nach /review-gate und grünen Tests, Merge nach main per
Pull Request, Commit-Hash vor jedem Colab-Lauf notieren und in metadata.json übernehmen.
Das Make-Target check-commit bricht ab, wenn gestagte Dateien unter data/raw/, .env,
*.joblib oder model_bundle/ liegen.

Abnahme: `make lint` und `make test` laufen grün; `uv pip install -e .` funktioniert;
`git status` zeigt nach `make train-quick` keine Daten- oder Modelldateien;
`make check-commit` schlägt bei einer testweise gestagten Datei in data/raw/ fehl.
```

**Schritt 0c – erster Push (manuell):**
```bash
git add .
git status            # prüfen: keine Daten, keine .env, kein Bundle
make check-commit
git commit -m "chore: project scaffold [R0]"
git push -u origin main
```
Danach den Commit-Hash in Zelle 2 des Notebooks eintragen und in Colab testen, ob `import lp` funktioniert.

### Phase 1 – Schema, Adapter-Basis und Dummy-Daten
```
Es liegt noch kein Datensatz vor. Baue deshalb die datensatzneutrale Grundlage.
(A) configs/canonical_schema.yaml nach docs/datenrestriktionen.md, Abschnitt 3: Felder, Typen
(nominal/ordinal/numeric/binary/date), Wertebereiche, Rolle, Priorität. src/lp/schema.py
erzeugt daraus ein pandera-Schema, mit und ohne Label-Spalte.
(B) src/lp/datasets/base.py: DatasetAdapter (load_raw, to_canonical, schema), gesteuert allein
durch configs/datasets/<name>.yaml mit Spaltenzuordnung, Rollen id/feature/label/sensitive/
leakage/display_only, Stufe D/P und Begründung. Dazu configs/datasets/_template.yaml. Ein
neuer Datensatz braucht nur eine neue YAML, eine eigene Klasse höchstens bei Sonderformaten.
(C) src/lp/datasets/dummy.py: python -m lp.datasets.dummy --rows 500 --seed 42 erzeugt
data/dummy/dummy.csv im Wunschschema mit Fehlwerten; das Label ist unabhängig von den
Merkmalen gezogen, is_dummy=true. Dazu tests/fixtures/ mit einer kleinen Datei, in der ein
bekanntes Signal steckt (nur für Lerntests).
(D) src/lp/datasets/profile.py: python -m lp.datasets.profile --dataset <name> schreibt
reports/data_profile_<name>.json mit Spalten, Typen, Fehlquoten, Verteilungen. Keine
Einzelzeilen, Kategorien mit n < 5 zusammenfassen, P1/P99 statt Minimum/Maximum, keine
Werte von ID- und Freitextspalten.
Keinen echten Datensatz suchen oder herunterladen [R4, R34, R52].
Abnahme: Tests für Umbenennen und Validierung über eine Beispiel-YAML inkl. verständlicher
Fehlermeldungen; Test, dass das Profil keine Einzelwerte seltener Kategorien enthält;
Dummy-Datei validiert gegen das Schema.
```

### Phase 2 – Bereinigung, EDA und Vorverarbeitung
```
Implementiere src/lp/data/clean.py (Dubletten, Plausibilitätsregeln aus dem Schema,
Ausreißermarkierung ohne Löschen) und src/lp/data/eda.py (Missingness je Spalte und
nach Label, Klassenverteilung, Verteilungen, Korrelationen, Ausgabe als Markdown + PNG).
Implementiere src/lp/features/preprocess.py: build_preprocessor(schema, config, model_family)
liefert einen ColumnTransformer. Imputation wählbar simple | mice | missforest
(IterativeImputer mit RandomForestRegressor), mit add_indicator=True. Encoding aus den
Schema-Typen ableiten: ordinal für geordnete, One-Hot für nominale Merkmale, optional
TargetEncoder für hochkardinale. Skalierung nur für logreg/mlp. Sensible Merkmale werden
ausgeschlossen, Merkmale der Rolle leakage nur per Config-Schalter für die Ablation. Test: jedes
Modell-Feature existiert im Datensatz und ist nicht sensitive/leakage/display_only [R52].
Funktion feature_mapping() liefert transformierte Spalte → Ursprungsmerkmal.
Lege notebooks/00_eda.ipynb an, das nur lp-Funktionen aufruft. Keine Spaltennamen im Code:
alles kommt aus dem Schema. Getestet wird auf Dummy-Daten; die EDA für Kapitel 4.2 entsteht
erst nach dem Datentor.
Abnahme: Leakage-Test (Imputationswerte hängen nur von Trainingsdaten ab), Test dass
sensible Merkmale nicht in den Features landen, Test für feature_mapping.
```

### Phase 3 – Regel-Score (3A) und Modell-Zoo (3B)
```
Setze nur den genannten Teil um. 3A braucht nur Phase 1, 3B zusätzlich Phase 2.
(3A) Implementiere configs/criteria.yaml und src/lp/scoring/rule_based.py: gewichteter
Kriterienscore 0–100 exakt nach docs/kriterienkatalog.md, Abschnitte 1 und 4 bis 6:
Dimensionen, Themengebiete, Normierung, Abdeckung mit Hochrechnung der Gewichte, Ampel
0–59 / 60–84 / 85–100 [R36, R37, R40–R42, R44, R48]. Eingabe sind die kanonischen Felder,
egal ob aus Datensatz oder Anwendung. Alle Kriterien anlegen, auch ohne Datenquelle [R54].
Erweiterung nur über die YAML [R45]. Matching-Score und Lückenanalyse in matching.py und
gap_analysis.py [R39].
Abnahme 3A: Die drei Rechenbeispiele aus docs/kriterienkatalog.md, Abschnitt 4.1 sind
Unit-Tests und stimmen auf zwei Nachkommastellen; Tests für fehlende Werte und Grenzwerte
(59/60, 84/85); Summe der Gewichte = 1,0 wird beim Laden geprüft.
(3B) Baseline für den Modellvergleich als sklearn-kompatibler Estimator mit predict_proba
(Score/100), nur aus Datensatzspalten. src/lp/models/zoo.py: Factory für logreg,
decision_tree, random_forest, xgboost, lightgbm, catboost, mlp (skorch), jeweils mit
Klassengewichtung und Optuna-Suchraum suggest_params(trial). build_pipeline(model,
preprocessor, sampler=None) liefert eine imblearn.pipeline.Pipeline.
Abnahme 3B: Jedes Modell fittet auf der Dummy-Datei und schlägt auf der Signal-Fixture den
Zufall.
```

### Phase 4 – Nested CV und Optuna
```
Erstelle zuerst nur einen Plan. Danach: src/lp/training/ mit
- split.py: einmaliger stratifizierter Hold-out (20 %), Indizes als Datei gespeichert;
- nested_cv.py: äußere StratifiedKFold(5), innere StratifiedKFold(3), Optuna-Studie je
  äußerem Fold und Modell, Sampler TPE oder Random bei gleichem n_trials, Zielmetrik
  average_precision; Optuna-Storage als SQLite-Datei mit load_if_exists, damit
  abgebrochene Colab-Läufe fortgesetzt werden; Out-of-Fold-Vorhersagen, beste Parameter
  und Laufzeiten werden pro Fold sofort als Parquet/JSON in output_dir gespeichert;
- run.py: run(config_path, output_dir) als zentrale Funktion fürs Notebook und als CLI;
  quick-Modus (Stichprobe, wenige Trials) für Tests.
Abnahme: `make train-quick` läuft lokal in wenigen Minuten durch; Test, dass kein
Hold-out-Index und kein äußerer Testindex in einer inneren Studie vorkommt.
```

### Phase 5 – Evaluation und Statistik
```
Implementiere src/lp/evaluation/: metrics.py (AUROC, PR-AUC, Precision/Recall/F1 am
Schwellenwert, Brier), calibration.py, bootstrap.py (stratifiziert, 95-%-KI), delong.py
(DeLong-Test für korrelierte AUROC), fairness.py (fairlearn MetricFrame: TPR-Differenz,
Selection-Rate-Differenz nach gender und Altersgruppen), report.py (ROC- und PR-Kurven
aller Modelle, Ergebnistabelle als CSV und Markdown).
Abnahme: DeLong gegen einen dokumentierten Referenzfall getestet; Report aus den
Out-of-Fold-Ergebnissen von Phase 4 erzeugbar.
```

### Phase 6 – SHAP
```
Implementiere src/lp/explain/shap_utils.py: TreeExplainer für Baummodelle, LinearExplainer
für logreg; Aggregation auf Ursprungsmerkmale über feature_mapping; globale Plots
(Beeswarm, mittlere |SHAP|, Dependence-Plots Top-5); explain_person(bundle, row) →
sortierte Liste {merkmal, wert, beitrag} plus Waterfall-Plot; Stabilität der Rangfolge
über die äußeren Folds (Spearman). Dokumentiere im Docstring, dass SHAP das
unkalibrierte Basismodell (Log-Odds) erklärt.
Abnahme: Tests auf der Fixture; Summe der SHAP-Werte + Basiswert = Modelloutput (Toleranz).
```

### Phase 7 – Synthetische Daten
```
Erstelle zuerst nur einen Plan. Implementiere src/lp/synth/: base.py (Protokoll Synthesizer
mit fit/sample), ctgan.py und copula.py als austauschbare Adapter, sampler.py
(SyntheticOversampler mit fit_resample, imblearn-kompatibel, fittet den Generator NUR auf
dem übergebenen Trainingsfold und ergänzt Fälle der Minderheitsklasse bis zu einem
konfigurierbaren Verhältnis; Epochen und GPU-Nutzung aus Config), fidelity.py (KS je
numerischem Merkmal, Total-Variation-Distanz je kategorialem Merkmal, Differenz der
Korrelationsmatrizen), utility.py (TRTR, TSTR, Augmentation; Test immer real),
privacy.py (Distance to Closest Record, einfache Membership-Inference-Abschätzung).
Reihenfolge in der Pipeline: Imputation → Synthese-Sampler → Encoding → Modell.
Integriere die Varianten in experiment.yaml.
Abnahme: Test, dass der Synthesizer keine Testfold-Daten sieht; Report-Tabellen.
```

### Phase 8 – Finales Modell und Model Bundle
```
Implementiere src/lp/training/final.py und src/lp/bundle/: Tuning des gewählten Modells
auf den gesamten 80 % Trainingsdaten, Refit, CalibratedClassifierCV, einmalige Bewertung
auf dem Hold-out. export.py schreibt model_bundle_<datum>_<modell>/ mit pipeline.joblib,
explainer.joblib, metadata.json (model_version, created_at, git_commit, dataset_name,
dataset_hash, input_schema, threshold, label_definition, package_versions),
feature_mapping.json, metrics.json, model_card.md und zippt es. load.py lädt ein Bundle,
prüft package_versions gegen die installierte Umgebung und input_schema gegen Daten.
check.py als CLI (python -m lp.bundle.check <ordner>): Vollständigkeit, Versionsvergleich,
Roundtrip-Vorhersage auf tests/fixtures/upload_sample.csv, Schema-Abgleich.
Schließe das Bundle an den ModelProvider des Backends an (falls Phase 10 fertig ist).
metadata.json enthält zusätzlich is_dummy.
Abnahme: Roundtrip-Test export → load → predict_proba identisch; End-to-End-Test Upload →
Prognose mit Mini-Bundle; Test, dass ein Dummy-Bundle ohne Freigabe nicht aktiv wird; Test, dass eine
Versionsabweichung eine klare Fehlermeldung erzeugt.
```

### Phase 9 – Trainings-Notebook für Colab
```
Erweitere das Gerüst notebooks/01_training.ipynb aus Phase 0 für Google Colab.
Zellen: (1) Python-Version ausgeben, Google Drive mounten, Ausgabeordner im Drive
festlegen; (2) Installationszelle aus Phase 0 unverändert übernehmen (GH_TOKEN aus
Colab-Secrets, fester REPO_COMMIT), zusätzlich requirements.txt installieren; REPO_COMMIT
in metadata.json des Bundles schreiben; (3) Datensatz aus dem
freigegebenen Ablageort laden, sonst Dummy-Daten mit deutlichem Hinweis; (4) Config wählen
(quick/full), GPU-Verfügbarkeit prüfen; (5) lp.training.run aufrufen; (6) Ergebnis-
tabellen, ROC/PR-Kurven, SHAP-Plots, Fairness-Tabellen anzeigen; (7) finales Modell
trainieren und Bundle nach Drive exportieren. Keine Fachlogik im Notebook.
Ergänze eine Anleitung docs/colab.md.
Abnahme: Notebook läuft lokal mit Jupyter im quick-Modus vollständig durch.
```

### Phase 10 – Backend
```
Das Backend muss ohne Model Bundle voll nutzbar sein: Ist MODEL_DIR leer, startet es mit
einem ModelProvider ohne Modell, /model meldet active=false, Prognose und SHAP sind null,
Regel-Score, Abdeckung, Lücken und Maßnahmen funktionieren. Bundles mit is_dummy=true nur bei
ALLOW_DUMMY_MODEL=true. Uploads werden gegen configs/canonical_schema.yaml geprüft, bei
aktivem Modell zusätzlich gegen dessen input_schema.
Implementiere das FastAPI-Backend in src/lp/api/ [R2–R9, R13–R15, R19, R25–R35, R39,
R44, R46–R48, R53]: Ein vorhandenes Bundle beim Start
aus MODEL_DIR laden (lp.bundle.load, Anschluss in Phase 8). SQLAlchemy-Modelle (Person, Upload, Job, Prediction mit model_version
und input_hash, ShapValue, RuleScore, SearchProfile, DevelopmentMeasure, Override mit
Begründung, AuditLog, User mit Rolle, Assessment (Einschätzung je Kriterium mit Quelle
und Datum), VoiceFeedback (nur aggregiert: Mittelwert, Anzahl, Zeitraum),
CriteriaVersion). DevelopmentMeasure mit Themengebiet, Status (absolviert, laufend,
geplant, offen), Zeitraum, Format, Anbieter, Lernpartner, Teilaufgaben, Follow-up.
Endpunkte: /auth/token; /uploads (CSV/XLSX,
Validierung, Fehlerbericht); /jobs/{id}; /persons (Filter
bereich=department, standort=location, position, level, status; Sortierung nach Score); /persons/{id}
(Soll-Ist-Abgleich, Matching-Score, Ampel, Prognose, SHAP, Lücken, Maßnahmenvorschläge);
/persons/{id}/assessments, /persons/{id}/voice, /persons/{id}/roadmap (von/bis, Status,
Themengebiet), /dashboard/tiles (gefilterte Aggregate); DELETE /persons/{id};
/search-profiles CRUD; /measures CRUD + /measures/{id}/ics; /overrides; /export/xlsx;
/export/pptx; /model (Metadaten und Kennzahlen des aktiven Bundles). Scoring als
BackgroundTask mit Statusfeld. Rollen hr_admin, coach, data_scientist, employee (nur eigene Daten),
serverseitig geprüft. Uploads idempotent über person_id, nicht benötigte Spalten
verwerfen und melden. python -m lp.demo.seed erzeugt gekennzeichnete Demodaten für
Maßnahmen, my Voice, Namen und Positionen; sie gelangen nie ins Training. Audit-Log für alle Zugriffe auf Personendaten; KI-Ausgaben mit ai_generated=true.
Abnahme: pytest mit TestClient je Endpunkt; End-to-End-Test: Upload der Dummy-Datei
→ Job → Score, Ampel und Lücken ohne Modell sowie mit einem simulierten ModelProvider.
```

### Phase 11 – Frontend
```
Implementiere die Streamlit-Oberfläche in src/lp/ui/ gemäß docs/ui-vorgaben.md
[R1–R4, R13, R14, R17, R30, R31, R38, R43–R48, R51, R53]. Plane zuerst die drei
Kernansichten Dashboard, Einsicht Kandidat/in und Einsicht Qualistand (Roadmap), dann:
Login; Upload (Datei, Validierungsbericht, Jobstatus); Dashboard (Ranking mit Ampel,
Kachelraster, Filter je Spalte plus Standort/Level, Suchprofil-Auswahl); Personen-Detail (Soll-Ist-Profil,
Matching-Score, Potenzialwahrscheinlichkeit mit Hinweis "KI-generiert – Entscheidung
trifft ein Mensch", SHAP-Waterfall, Lücken, Maßnahmen, Override mit Pflichtbegründung);
Suchprofile; Maßnahmenverwaltung mit ICS-Erinnerungen; Export XLSX/PPT; Modellseite
(Kennzahlen, Model Card). UI nur über die API, nie direkt auf die Datenbank.
Abnahme: docs/ui-vorgaben.md, Abschnitt 6; Durchlauf nur mit Demodaten und
ohne Modell (Hinweis „Kein Modell aktiv“), Screenshots für Kapitel 5 in thesis/abbildungen/,
als Demodaten erkennbar.
```

### Phase 12 – Docker und Dokumentation
```
docker-compose.yml mit db (postgres:16), api (MODEL_DIR als Volume), ui; Healthchecks;
README mit Schritten: Notebook in Colab ausführen → Bundle herunterladen → nach
models/active/ entpacken → make up. Datasheet (nach dem Datentor) und Model Card in docs/.
Abnahme: frische Installation nach README funktioniert.
```

### Phase 13 – Schulungssuche und kontrolliertes Nachtraining
```
(A) Schulungssuche [R50]: Protokoll TrainingSource in src/lp/training_search/ mit einem
Anbieter, dessen API-Schlüssel aus .env kommt. Schlage den Anbieter zuerst mit Kosten und
Nutzungsbedingungen vor und warte auf Freigabe. Suchanfragen entstehen nur aus
Themengebiet, Kriterium und Format, nie aus Personendaten. Treffer mit Titel, Anbieter,
URL, Abrufdatum und Status "vorgeschlagen" speichern; Übernahme in den Maßnahmenkatalog
erst nach Freigabe durch hr_admin. Fehler und fehlende Schlüssel klar melden, keine
Treffer erfinden.
(B) Nachtraining [R49]: python -m lp.training.compare vergleicht ein neues Bundle mit dem
aktiven auf demselben, von beiden Modellen ungenutzten Testsatz (AUROC, PR-AUC,
Kalibrierung, Fairness) und schreibt einen Bericht. Aktivierung nur durch einen Menschen,
mit Audit-Eintrag. Übersteuerungen sind keine Trainingslabels. Kriterien und Gewichte
versionieren; jeder Score speichert seine criteria_version.
Abnahme: Tests mit gemocktem Anbieter; Test, dass keine Personendaten in Suchanfragen
stehen; Vergleichsbericht für zwei Mini-Bundles.
```

---

## 12 Typische Fallstricke

- **Fachlogik im Notebook:** Das Backend kann das Modell dann nicht laden. Fachlogik gehört immer in `src/lp/`.
- **Versionsdrift zwischen Colab und Backend:** Feste Versionen verwenden und beim Laden prüfen (Abschnitt 5).
- **Leakage:** Vorverarbeitung oder Synthese außerhalb der Pipeline bzw. auf allen Daten; Hold-out zu früh angeschaut; Merkmale aus dem Auswahlprozess unkritisch verwendet.
- **Proxy-Label:** Ein Label wie „befördert“ ist nicht gleich „Führungspotenzial“. Das muss in der Arbeit begründet und als Limitation diskutiert werden.
- **Sitzungsabbrüche in Colab:** Studien und Zwischenergebnisse im Drive speichern.
- **Dummy-Ergebnisse in der Arbeit:** Zahlen aus Läufen mit `is_dummy=true` sind keine Ergebnisse.
- **Ergebnisse vor Daten geschrieben:** Kapitel 6 bis 8 entstehen erst nach dem echten Lauf. Vorher formulierte Befunde verleiten dazu, sie zu bestätigen.
- **Vibe Coding:** Nach jeder Phase von Claude Code die zentralen Entscheidungen erklären lassen; die Decision Records liegen in `thesis/entscheidungen/`. Im Kolloquium musst du jede Entscheidung selbst begründen können.
- **Offenlegung:** Die Nutzung von Claude Code gehört in die Erklärung zur Nutzung generativer KI.

---

## 13 Zuordnung zur Masterarbeit

Der Kapitelplan mit Seitenzahlen steht in `thesis/gliederung.md`. `/write-chapter <nummer>` erstellt Entwürfe, `/implement-phase` aktualisiert nach jeder Phase die betroffenen Abschnitte.

| Phase | Module | Kapitel | Beleg für den Text |
|---|---|---|---|
| 0 | Gerüst, Git-Workflow | 5.1 | Repository, Decision Record |
| 1 | `datasets/`, `schema.py` | 3.1, 4.1, 5.1 | `canonical_schema.yaml`; nach dem Datentor Datenprofil |
| 2 | `data/`, `features/` | 4.2–4.4 | EDA-Bericht (Datentor), Leakage-Tests |
| 3A | `scoring/` | 5.2 | `criteria.yaml`, Rechenbeispiele |
| 3B, 4 | `models/`, `training/` | 4.6 | `experiment.yaml`, Lauf-Metadaten |
| 5 | `evaluation/` | 6.1, 6.3 | `reports/<run_id>/` |
| 6 | `explain/` | 5.3, 6.2 | SHAP-Berichte |
| 7 | `synth/` | 4.5, 6.4 | Berichte zu Fidelity, Utility, Privacy |
| 8, 9 | `bundle/`, Notebook | 4.6, 5.1, 5.3 | `metadata.json`, `metrics.json` |
| 10 | `api/` | 5.1, 5.3, 5.4 | Endpunkte, Tests je R-ID |
| 11 | `ui/` | 5.5 | Screenshots mit Demodaten |
| 12, 13 | Betrieb, Schulungssuche | 5.1, 5.4, 8 | README, Model Card |
| – | Expertenevaluation | 6.5 | Leitfaden, Auswertung |

**Was schon ohne Datensatz geschrieben werden kann:** 2, 3, 1 (Endfassung zuletzt), 4.3 bis 4.6 als Methodenbeschreibung, 5. **Was wartet:** 4.1, 4.2, 6, 7, 8, Abstract.
