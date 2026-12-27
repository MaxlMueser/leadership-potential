---
name: workflows
description: Übersicht aller Projekt-Workflows und wann welcher passt.
disable-model-invocation: true
---

# Workflows dieses Projekts

Gib dem Nutzer diese Übersicht aus und empfiehl anhand seiner aktuellen Situation (`docs/progress.md`, `git status`, `uv run python thesis/tools/thesis.py status`) den passenden nächsten Workflow.

| Befehl | Wann | Ergebnis |
|---|---|---|
| `/implement-phase <n>` | Nächste Phase aus `docs/bauplan.md` umsetzen | Plan → Code → Tests → Review-Gate → Decision Record → Commit-Vorschlag |
| `/review-gate [scope]` | Vor jedem Commit oder nach manuellen Änderungen | Zusammengeführtes Verdict von code-reviewer, qa-tester, ml-auditor |
| `/onboard-dataset <name>` | Die Betreuerin hat den Datensatz geliefert | Profil, freigegebene Zuordnung, Datensatz-Config, angepasste Gewichte |
| `/run-experiment <config>` | Pipeline lokal im quick-Modus prüfen oder Colab-Lauf vorbereiten | Lauf, Kennzahlenübersicht aus `reports/`, Colab-Anleitung |
| `/release-bundle <pfad>` | Neues Model Bundle aus Colab ins Backend übernehmen | Validiertes Bundle in `models/active/` |
| `/decision-log <thema>` | Eine Designentscheidung festhalten | Decision Record mit Kapitelbezug |
| `/write-chapter <nr>` | Kapitel oder Abschnitt der Masterarbeit entwerfen | Freigegebener Argumentationsplan → Entwurf → Review → Protokoll → deine Aufgaben |
| `/review-chapter <nr>` | Eigenen oder überarbeiteten Text prüfen lassen | Verdict mit Befunden aus Betreuersicht |
| `/research <frage>` | Literatur-, Bibliotheks- oder Codefrage | Belegte Antwort mit Quellen |
| `/handoff` | Am Ende einer Arbeitssitzung | Aktualisiertes `docs/progress.md` mit Phasen- und Kapitelstand |

Typischer Zyklus pro Phase: `/implement-phase` → (`/research` bei offenen Fragen) → `/review-gate` läuft darin automatisch → `/write-chapter` für die freigewordenen Abschnitte → `/handoff`.
Ohne Datensatz: Reihenfolge aus `docs/bauplan.md`, Abschnitt 3.2; parallel die Abschnitte mit `wartet-auf: jetzt`.
Typischer Zyklus pro Experiment (nach dem Datentor): `/run-experiment quick` → Colab-Lauf → `/release-bundle` → `/decision-log`.
