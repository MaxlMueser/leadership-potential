# Git-Workflow

## Branches

- `main` enthält nur geprüften Stand. Änderungen kommen per Pull Request dorthin.
- Jede Phase aus `docs/bauplan.md` bekommt einen Branch `phase-<n>-<thema>`, z. B. `phase-1-schema` oder `phase-3a-regel-score`.
- Ausnahme: Das Projektgerüst aus Phase 0 ist der erste Commit und geht direkt auf `main`.

```bash
git switch main
git pull
git switch -c phase-1-schema
```

## Commits

Conventional Commits mit der ID der betroffenen Anforderung aus `docs/prototyp-vorgaben.md`:

```
<typ>(<bereich>): <beschreibung> [R-ID]
```

- Typen: `feat`, `fix`, `test`, `docs`, `refactor`, `chore`.
- Beispiel: `feat(preprocess): add MICE imputation option [R4]`.
- Mehrere Anforderungen: `[R36, R37]`. Das Gerüst ohne eigene Anforderung trägt `[R0]`.
- `uv.lock` und `requirements.txt` werden mitcommittet. Nach jeder Änderung an den Abhängigkeiten `make requirements` ausführen.

## Vor dem Commit

```bash
git add <dateien>
git status
make check-commit
```

`make check-commit` bricht ab, wenn gestagte Dateien unter `data/raw/` oder `model_bundle/` liegen, `.env` heißen oder auf `.joblib` enden. Das gilt auch für Varianten wie `.env.local` und `model_bundle_<datum>_<modell>/`; `.env.example` ist erlaubt. Eine gemeldete Datei mit `git restore --staged <datei>` aus dem Staging nehmen (vor dem allerersten Commit: `git rm --cached <datei>`).

Das Target läuft nicht automatisch, sondern muss vor jedem Commit aufgerufen werden.

## Vor dem Push

1. `make lint` und `make test` sind grün.
2. `/review-gate` meldet `GATE: OPEN`.
3. Erst dann `git push -u origin <branch>`. Kein `--force`.

## Merge nach `main`

1. Auf GitHub einen Pull Request vom Phasen-Branch nach `main` öffnen.
2. In der Beschreibung die Abnahmekriterien der Phase und die R-IDs nennen.
3. Mergen, lokal `main` aktualisieren und den Phasen-Branch löschen.

## Commit-Hash und Colab-Läufe

Jeder Lauf muss sich einem Codestand zuordnen lassen:

1. Vor dem Lauf alles committen und pushen; Colab installiert nur, was auf GitHub liegt.
2. Hash mit `git log --oneline -1` ablesen und notieren.
3. In Zelle 2 von `notebooks/01_training.ipynb` als `REPO_COMMIT` eintragen.
4. Denselben Hash als `git_commit` in die `metadata.json` des Model Bundles übernehmen. Ab Phase 9 erledigt das Notebook diesen Schritt.

Der Hash im Notebook zeigt auf den Commit, der das Paket enthält. Wird das Notebook danach selbst committet, bleibt der eingetragene Hash gültig.

## Zugangsdaten

- Lokal übernimmt der Git Credential Manager die Anmeldung bei GitHub.
- Colab nutzt einen Fine-grained Token: nur dieses Repository, nur „Contents: Read“, mit Ablaufdatum. Er liegt als `GH_TOKEN` in den Colab-Secrets.
- Tokens stehen nie in Notebook-Zellen, Dateien, Commits, Remote-URLs oder Chats. Ein Token, der dort gelandet ist, wird auf GitHub widerrufen und neu erzeugt.
