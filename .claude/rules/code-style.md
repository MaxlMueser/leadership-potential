---
paths:
  - "src/**/*.py"
  - "tests/**/*.py"
  - "notebooks/**/*.ipynb"
---

# Code Style

Ruff-Konfiguration in `pyproject.toml` ist maßgeblich (`line-length = 100`, Regeln `E, F, I, B, UP, SIM, N, D, PD, NPY, PL, RUF`, Docstring-Konvention `google`). Formatierung übernimmt `ruff format` automatisch per Hook.

## Allgemein
- Bezeichner, Kommentare und Docstrings auf Englisch; UI-Texte und Fehlermeldungen für Endnutzer auf Deutsch.
- Vollständige Type Hints, auch für Rückgaben; `from __future__ import annotations` in jedem Modul.
- Funktionen tun eine Sache und bleiben unter ca. 40 Zeilen; öffentliche Funktionen haben Google-Docstrings mit Args, Returns, Raises.
- Konfiguration als pydantic-Modelle, einfache Wertobjekte als `@dataclass(frozen=True)`.
- `pathlib.Path` für Pfade, `logging` für Ausgaben, spezifische Exceptions mit verständlicher Meldung.
- Kommentare erklären das Warum; das Was erklärt der Code.

## pandas und numpy
- Transformationen geben neue Objekte zurück (Method Chaining, `.assign`, `.loc`); Spaltenzugriff über Namen aus dem Schema.
- Vektorisierte Operationen statt Zeilenschleifen.
- Zufall über `np.random.default_rng(seed)`.

## scikit-learn-Konventionen für eigene Komponenten
- `__init__` speichert nur die übergebenen Parameter unverändert; Validierung und Ableitungen in `fit`.
- Gelernte Attribute enden auf `_`; `fit` gibt `self` zurück; `check_is_fitted` in `transform`/`predict`.
- `get_feature_names_out` implementieren, damit SHAP-Aggregation funktioniert.
- Klassen leben in importierbaren Modulen unter `lp`, damit gespeicherte Pipelines ladbar bleiben.

## Tests
- Spiegelstruktur: `src/lp/features/preprocess.py` → `tests/features/test_preprocess.py`.
- Testnamen beschreiben das Verhalten: `test_<einheit>_<verhalten>_<bedingung>`.
- Kleine, deterministische Fixtures; Markierung `@pytest.mark.slow` für Tests über 5 Sekunden.

## Notebooks
- Eine Zelle pro Schritt, oben eine Markdown-Zelle mit Zweck; nur Aufrufe öffentlicher `lp`-Funktionen und Anzeige.

## Commits
- Conventional Commits mit Anforderungs-ID, z. B. `feat(preprocess): add MICE imputation option [R4]`.
