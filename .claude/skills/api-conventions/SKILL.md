---
name: api-conventions
description: FastAPI-Konventionen für Router, Schemas, Datenbank, Hintergrundjobs, Rollen und Audit-Log. Use when creating or changing endpoints, DB models or scoring jobs.
paths:
  - "src/lp/api/**"
user-invocable: false
---

# API Conventions

## Aufbau
```
src/lp/api/
  main.py            # App-Factory create_app(), lädt Bundle beim Start (lifespan)
  deps.py            # get_db, get_model_provider, get_current_user, require_role(...)
  auth.py            # JWT, Passwort-Hashing
  db.py, models.py   # SQLAlchemy 2 (Mapped[...]-Stil), Alembic-Migrationen
  schemas.py         # pydantic-Request/Response-Modelle
  jobs.py            # Scoring-Job
  routers/           # uploads, jobs, persons, search_profiles, measures, overrides, assessments, voice, dashboard, training_search, export, model
```

## Regeln
- **Ohne aktives Modell** startet die API: `GET /model` meldet `active=false`, Prognose und SHAP sind `null`, Regel-Score, Abdeckung, Ampel, Lücken und Maßnahmen funktionieren. Zugriff auf das Modell nur über `ModelProvider`.
- Jede Route hat Request- und Response-Modell (`response_model`), Rollen-Dependency und Tag.
- Routen sind dünn: Validierung → Service-Funktion → Antwort. Fachlogik liegt in `lp.scoring` und `lp.explain`.
- Fehlerformat: `{"detail": {"code": "SCHEMA_INVALID", "message": "...", "errors": [...]}}` mit passenden HTTP-Codes (400, 401, 403, 404, 409, 422).
- Scoring-Job: `BackgroundTasks` + Tabelle `jobs(status: queued|running|done|failed, error, created_at, finished_at)`; die UI pollt `GET /jobs/{id}`.
- Jede Prediction speichert `model_version, job_id, input_hash, created_at, ai_generated=True`.
- Audit-Log über eine Dependency bzw. Service-Funktion `audit(user, action, person_id)`.
- Tests mit `TestClient`, SQLite in-memory und einem in der Fixture erzeugten Mini-Bundle.
