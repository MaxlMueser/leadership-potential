# Design Rules

Architektur- und Produktprinzipien des Prototyps. Sie leiten sich aus den Anforderungen der Betreuerin und dem Exposé ab und sind zugleich die Designprinzipien des Artefakts im Sinne des DSR.

## Schichten und Abhängigkeitsrichtung
```
ui (Streamlit)  →  api (FastAPI)  →  core (lp.datasets, features, models, training,
                                          evaluation, explain, synth, scoring, bundle)
notebooks       →  core
```
- Abhängigkeiten zeigen nur nach rechts. `core` importiert weder FastAPI noch Streamlit noch SQLAlchemy.
- Die UI spricht ausschließlich über HTTP mit der API.
- Notebooks rufen nur öffentliche Funktionen aus `core` auf; Fachlogik lebt in `src/lp/`.

## Verträge zwischen den Teilen
- **Datenvertrag:** `configs/datasets/<name>.yaml` + `lp.schema` definieren Spalten, Rollen (id/feature/label/sensitive/leakage/display_only), Typen und Wertebereiche. Die fachlichen Felder stehen datensatzunabhängig in `configs/canonical_schema.yaml`; ein Datensatz wird nur darauf abgebildet. Solange keiner vorliegt, validiert der Upload gegen dieses Schema.
- **Model Bundle:** die einzige Schnittstelle zwischen Training und Backend (Inhalt siehe Skill `model-bundle`). Das Backend kennt keine Trainingslogik.
- **Konfiguration:** Experimentparameter, Kriteriengewichte, Ampelgrenzen und Pfade stehen in `configs/*.yaml`; der Code liest sie über pydantic-Modelle.

## Austauschbarkeit
- Datensätze über `DatasetAdapter`, Synthesizer über das Protokoll `Synthesizer`, Modelle über die Factory in `lp.models.zoo`. Ein neuer Datensatz, Synthesizer oder Modelltyp ist eine neue Klasse plus Config-Eintrag.
- Eigene Transformer und Estimator folgen der scikit-learn-API, damit sie in `Pipeline`, CV und Serialisierung funktionieren.

## Mensch im Mittelpunkt (Human-in-the-Loop)
- Das System gibt Empfehlungen; eine Person entscheidet. Jede KI-Ausgabe trägt `ai_generated=true` und wird in der UI als KI-generiert gekennzeichnet.
- Zu jeder Prognose gehört eine lokale Erklärung (SHAP) und der regelbasierte Kriterienscore als nachvollziehbare Referenz.
- Übersteuerungen sind jederzeit möglich, brauchen eine Begründung und landen im Audit-Log.
- Ergebnisse werden als Entwicklungsorientierung formuliert („Entwicklungsfeld“, „Stärke“), nicht als Urteil über die Person.

## Nachvollziehbarkeit
- Jede gespeicherte Bewertung referenziert `model_version`, `job_id`, `input_hash` und Zeitstempel.
- Jeder Experimentlauf speichert Config, Git-Commit, Daten-Hash und Paketversionen unter `reports/<run_id>/`.
- Anforderungen aus `docs/prototyp-vorgaben.md` tragen IDs (R1, R2, …). Commits, Tests und Decision Records verweisen auf diese IDs, damit die Evaluation (Kapitel 6) jede Anforderung einem Artefaktbestandteil zuordnen kann.

## Einfachheit vor Vollständigkeit
- Prototyp-Niveau: eine Maschine, `docker compose up`, keine Message Queue, keine Microservices. Erweiterungspfade (z. B. RQ/Redis, MLflow-Registry) werden im Decision Record notiert statt gebaut.
