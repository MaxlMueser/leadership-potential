# Security

Der Prototyp verarbeitet Personaldaten (der Datensatz kommt von der Betreuerin und liegt noch nicht vor) und fällt als HR-System unter die Hochrisiko-Kategorie der KI-VO. Die Regeln gelten von Anfang an, damit die Übernahme des Datensatzes keine Umbauten erfordert.

## Daten
- Der Datensatz liegt ausschließlich unter `data/raw/` bzw. außerhalb des Repositories; Entwicklung und Tests laufen mit `tests/fixtures/` und `data/dummy/`.
- Claude Code liest keine Einzeldatensätze, nur das aggregierte Profil aus `lp.datasets.profile` und auch das erst, wenn die Nutzung geklärt ist (`docs/datenrestriktionen.md`, Abschnitt 6). Vertrauliche Unterlagen der Betreuerin bleiben außerhalb des Repositories.
- Personen werden über pseudonyme IDs geführt; Klarnamen sind kein Teil des Schemas.
- Notebook-Ausgaben enthalten nur Aggregate (Kennzahlen, Plots); Zellen mit Einzeldatensätzen vor dem Commit leeren (`nbstripout`).

## Secrets
- Secrets (JWT-Secret, DB-Passwort, GitHub-Token) kommen aus Umgebungsvariablen bzw. Colab-Secrets; im Repo steht nur `.env.example` mit Platzhaltern.

## Eingaben
- Uploads: Dateiendung und MIME-Typ prüfen (CSV, XLSX), Größen- und Zeilenlimit aus `technical-defaults.md`, danach pandera-Schema. Fehlermeldungen nennen Spalte und Regel, nicht den Datenwert.
- Alle API-Eingaben über pydantic-Modelle; Datenbankzugriffe über SQLAlchemy-Parameterbindung.

## Ausgaben
- XLSX/CSV-Export: Zellwerte, die mit `=`, `+`, `-`, `@`, Tab oder Carriage Return beginnen, mit vorangestelltem `'` exportieren (Schutz vor Formel-Injection).
- Logs und Fehlermeldungen enthalten IDs und Zähler, keine Merkmalswerte von Personen.

## Authentifizierung und Rechte
- OAuth2 Password Flow mit JWT (kurze Laufzeit, z. B. 60 Minuten); Passwort-Hashing mit Argon2 (`pwdlib`).
- Rollen `hr_admin`, `coach`, `data_scientist`, `employee` (nur eigene Daten); jede Route prüft die Rolle serverseitig über eine Dependency.
- Audit-Log für jeden Lese- und Schreibzugriff auf Personendaten: wer, wann, was, welche Person.

## Modelle
- `joblib.load` nur für Bundles aus `MODEL_DIR` (vertrauenswürdige, selbst erzeugte Artefakte); Pickle-Dateien aus fremden Quellen werden nie geladen.
- Sensible Merkmale (Rolle `sensitive`) sind nie Modell-Input; sie dienen nur dem Fairness-Audit.

## Abhängigkeiten
- `uv run pip-audit` vor jedem Meilenstein; bekannte Schwachstellen in einem Decision Record bewerten.
- Lizenzen neuer Pakete prüfen; `sdv`/`ctgan` stehen unter der Business Source License (nicht-produktive Nutzung erlaubt).
