---
paths:
  - "thesis/**"
---

# Thesis

Verbindlich ist `thesis/schreibrichtlinien.md`; vor dem ersten Schreiben in einer Sitzung lesen. Immer gilt:

- Kein Ich, Wir oder man. Aktiv, sachlich, Deutsch.
- Belege als `[@schluessel, S. x]` aus `thesis/literatur.bib`; ungeprüfte Seite `{{SEITE}}`. Neue Quellen erst nach DOI-Prüfung über `/research`.
- Zahlen nur aus echten Läufen (`reports/`, `models/active/`), sonst `{{ERGEBNIS: …}}`. Nie aus `is_dummy=true`.
- Position des Nutzers nicht erfinden: `{{EIGENLEISTUNG: Frage}}`.
- Abschnittskommentare (`<!-- abschnitt: … -->`) erhalten; sie steuern den Status.
- Text mit Status `ueberarbeitet` oder `final` gehört dem Nutzer; nur auf ausdrückliche Anweisung ändern.
- Jede KI-Nutzung steht in `thesis/ki-nutzung.md`.
- Nach Änderungen `uv run python thesis/tools/thesis.py check <datei>`.
