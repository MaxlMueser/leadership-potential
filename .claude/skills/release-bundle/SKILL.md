---
name: release-bundle
description: Validiert ein aus Colab heruntergeladenes Model Bundle und aktiviert es für das Backend.
argument-hint: "[pfad zum bundle-zip oder -ordner]"
disable-model-invocation: true
allowed-tools: Read, Glob, Bash(uv run *), Bash(make up), Bash(make down)
---

# Bundle freigeben: $0

1. Entpacken nach `models/staging/<bundle-name>/`.
2. Vollständigkeit: alle Dateien aus dem Skill `model-bundle` vorhanden.
3. `uv run python -m lp.bundle.check models/staging/<bundle-name>` – Versionsvergleich, Roundtrip-Vorhersage auf `tests/fixtures/upload_sample.csv`, Schema-Abgleich mit `configs/datasets/<dataset>.yaml`.
   Bei `is_dummy=true` in `metadata.json`: nicht freigeben. Für einen reinen Funktionstest nur auf ausdrücklichen Wunsch mit `ALLOW_DUMMY_MODEL=true`.
4. Kennzahlen aus `metrics.json` mit dem in `docs/progress.md` vermerkten aktiven Modell vergleichen und als Tabelle ausgeben.
5. Nach Bestätigung des Nutzers: bisheriges `models/active/` nach `models/archive/<datum>/` verschieben, neues Bundle nach `models/active/`, Backend neu starten (`make down && make up`), `GET /model` prüfen.
6. `docs-scribe` aktualisiert `docs/model_card.md` und `docs/progress.md`.

Freigegeben ist das Bundle, wenn Schritt 3 ohne Fehler läuft und `GET /model` die neue `model_version` meldet.
