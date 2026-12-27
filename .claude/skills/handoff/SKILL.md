---
name: handoff
description: Schließt eine Arbeitssitzung ab und aktualisiert docs/progress.md für die nächste Sitzung.
disable-model-invocation: true
allowed-tools: Read, Edit, Write, Bash(git status), Bash(git log *), Bash(git diff *), Bash(uv run python thesis/tools/thesis.py *)
---

# Sitzungsübergabe

Aktualisiere `docs/progress.md` (anlegen, falls nicht vorhanden):

```
# Fortschritt
Stand: <Datum>   Letzter Commit: <hash kurz> <nachricht>
## Phasen
| Phase | Status (offen/in Arbeit/fertig) | Letztes Verdict | Notiz |
## Datensatz
<keiner | Name, Freigabe vom …>
## Masterarbeit
| Kapitel | offen | entwurf | ueberarbeitet | final | offene Marker |
KI-Genehmigung: <offen | erteilt am …>
## Aktives Modell
<model_version, AUROC/PR-AUC aus models/active/metrics.json oder „keins“>
## Diese Sitzung
- erledigt: ...
- Entscheidungen: <Links auf Decision Records>
## Offene Punkte
- ...
## Nächster Schritt
<ein konkreter Befehl, z. B. /implement-phase 5>
```

Quellen: `uv run python thesis/tools/thesis.py status`, `git log --oneline -15`, `git status`, `reports/`, `models/active/metadata.json`, Decision Records. Uncommittete Änderungen als Warnung oben vermerken.
