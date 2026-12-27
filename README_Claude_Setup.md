# Claude-Code-Setup für den Prototyp

Dieses Paket enthält Subagents, Skills, Workflows und Projektregeln für den Prototyp **und** den Text der Masterarbeit mit Claude Code. Es setzt keinen Datensatz voraus. Es folgt den aktuellen Claude-Code-Konventionen (Stand Dezember 2026): Subagents in `.claude/agents/` ([Doku](https://code.claude.com/docs/en/sub-agents)), Skills in `.claude/skills/<name>/SKILL.md` ([Doku](https://code.claude.com/docs/en/skills)), Regeln in `.claude/rules/` ([Doku](https://code.claude.com/docs/en/memory)), Hooks in `.claude/settings.json` ([Doku](https://code.claude.com/docs/en/hooks)).

## Zuordnung zu deinen Wunschdateien

| Gewünscht | Umsetzung in Claude Code | Warum so |
|---|---|---|
| CLAUDE.md | `CLAUDE.md` im Wurzelverzeichnis | Ziel, Struktur, Regeln; lädt bei jedem Start |
| Kapitel der Masterarbeit | `thesis/` mit `/write-chapter`, `/review-chapter` und zwei Subagents | Text entsteht parallel zum Code aus denselben Belegen |
| Skills.md | 8 Wissens-Skills unter `.claude/skills/<name>/SKILL.md` | Jeder Skill ist ein eigener Ordner; Claude lädt ihn automatisch, sobald es an passenden Dateien arbeitet (`paths`) |
| Subagents | 7 Dateien unter `.claude/agents/` | Eigener Kontext, eigene Tools, eigenes Modell |
| Workflows.md | 11 Slash-Commands unter `.claude/skills/` mit `disable-model-invocation: true`; `/workflows` ist die Übersicht | Custom Commands sind in Skills aufgegangen; manuell ausgelöste Workflows kosten keinen Kontext |
| DesignRules.md | `.claude/rules/design-rules.md` | Wird bei Sitzungsstart geladen |
| technical_defaults.md | `.claude/rules/technical-defaults.md` | Wird bei Sitzungsstart geladen |
| security.md | `.claude/rules/security.md` + Hooks | Regeln plus technische Absicherung |
| code_style.md | `.claude/rules/code-style.md` | Lädt nur, wenn Claude Python-Dateien oder Notebooks liest oder bearbeitet (`paths`) |

## Inhalt

```
CLAUDE.md                          # Projektkontext, bindet die Vorgaben aus docs/ ein
docs/                              # Vorgaben, Exposé, Literaturdossier, Bauplan
thesis/                            # Kapitelgerüste, Richtlinien, Quellen, Word-Vorlage, Prüfskript
.claude/
├── settings.json                  # Berechtigungen + Hooks
├── hooks/
│   ├── guard_paths.py             # blockiert Zugriffe auf data/raw/ und .env (auch per Bash/grep)
│   └── format_py.py               # ruff format + ruff check --fix nach jedem Edit
├── rules/
│   ├── design-rules.md            # Schichten, Verträge, Human-in-the-Loop, Nachvollziehbarkeit
│   ├── technical-defaults.md      # Seeds, CV, Metriken, Ports, Limits
│   ├── security.md                # Daten, Secrets, Uploads, Export, Auth, Modelle
│   ├── thesis-style.md            # Schreibregeln, lädt nur bei Dateien in thesis/
│   └── code-style.md              # Python-, pandas-, sklearn-, Test- und Commit-Stil
├── agents/
│   ├── code-reviewer.md           # PASS / PASS WITH NOTES / NEEDS CHANGES
│   ├── qa-tester.md               # Happy/Edge/Error-Tests schreiben, ausführen, berichten
│   ├── deep-researcher.md         # Web, Literatur (Crossref-geprüft), Bibliotheksdoku, Codebase
│   ├── ml-auditor.md              # SOUND / SOUND WITH CAVEATS / FLAWED
│   ├── docs-scribe.md             # Decision Records, Model Card, Datasheet, Fortschritt
│   ├── thesis-writer.md           # Kapitelentwürfe nach freigegebenem Plan
│   └── thesis-reviewer.md         # ANNEHMBAR / ÜBERARBEITEN / NEU SCHREIBEN
└── skills/
    ├── leakage-guard/             # Wissen (automatisch)
    ├── experiment-protocol/
    ├── shap-explain/
    ├── synthetic-data/
    ├── model-bundle/
    ├── api-conventions/
    ├── streamlit-ui/
    ├── colab-notebook/
    ├── workflows/                 # /workflows – Übersicht
    ├── implement-phase/           # /implement-phase <n>
    ├── onboard-dataset/           # /onboard-dataset <name> – Datentor
    ├── write-chapter/             # /write-chapter <nr>
    ├── review-chapter/            # /review-chapter <nr>
    ├── review-gate/               # /review-gate [scope]
    ├── run-experiment/            # /run-experiment quick|full
    ├── release-bundle/            # /release-bundle <pfad>
    ├── decision-log/              # /decision-log <thema>
    ├── research/                  # /research <frage> (läuft im deep-researcher-Kontext)
    └── handoff/                   # /handoff
```

## Subagents im Überblick

| Agent | Tools | Modell | Darf ändern | Ergebnis |
|---|---|---|---|---|
| code-reviewer | Read, Grep, Glob, Bash | opus | nein | Verdict + Befunde mit Datei:Zeile |
| qa-tester | Read, Grep, Glob, Bash, Write, Edit | sonnet | nur `tests/` | Pass/Fail je Fall (Happy, Edge, Error) |
| deep-researcher | Read, Grep, Glob, Bash, WebSearch, WebFetch | opus | nein | Antwort + Belegtabelle mit Evidenzgrad; Projektgedächtnis |
| ml-auditor | Read, Grep, Glob, Bash | opus (effort max) | nein | Methodik-Verdict + Sätze für Limitationen |
| docs-scribe | Read, Grep, Glob, Write, Edit | sonnet | nur `docs/`, `thesis/entscheidungen/`, README | Dokumente mit Herkunft jeder Zahl |
| thesis-writer | Read, Grep, Glob, Write, Edit, Bash | opus | nur `thesis/kapitel/`, `thesis/abbildungen/` | Entwurf mit Belegen und Markern |
| thesis-reviewer | Read, Grep, Glob, Bash | opus | nein | Verdict + Befunde + Kolloquiumsfragen |

„Darf ändern“ ist eine Anweisung an den Agenten, keine technische Sperre; prüfe Änderungen mit `git diff`.

Ein Hinweis zu „Zero Context“: Subagents sehen den Gesprächsverlauf nicht, laden aber `CLAUDE.md` und die Regeln. Das ist für den Reviewer gewollt, denn er soll gegen die Projektregeln prüfen. Für ein völlig regelfreies Review kannst du in `code-reviewer.md` `omitClaudeMd: true` ergänzen.

## Installation

1. Neues Repo-Verzeichnis anlegen, `uv` installieren.
2. Den gesamten Inhalt des Zip-Archivs in das Repo-Wurzelverzeichnis kopieren: `CLAUDE.md`, `.claude/`, `docs/`, `thesis/`. Eine ältere Fassung überschreiben; hast du Dateien selbst geändert, vorher committen und mit `git diff` abgleichen.
3. Vier Dateien aus `docs/` lädt `CLAUDE.md` bei jedem Start (Vorgaben, Kriterien, Oberfläche, Daten), die übrigen liest Claude bei Bedarf. Mit `/memory` prüfen, ob die vier geladen sind. Die Original-PDFs der Betreuerin gehören nicht ins Repo, das Repo bleibt privat.
   Für den Word-Export zusätzlich [pandoc](https://pandoc.org/installing.html) installieren.
4. Claude Code im Repo starten. Mit `/agents` die Subagents und mit `/` die Workflows prüfen.
5. Mit `/implement-phase 0` beginnen. Die Hooks setzen `uv` voraus; sie funktionieren erst, wenn Phase 0 das uv-Projekt angelegt hat. Bis dahin melden sie ggf. Fehler, die du ignorieren kannst.

Unter Windows laufen die Hooks über Git Bash bzw. PowerShell mit `uv` im PATH; alle Befehle nutzen `uv run`, deshalb gibt es keine plattformspezifischen Pfade wie `.venv/Scripts/python`.

## Empfohlener Ablauf

- Ohne Datensatz: Phasen 0 → 1 → 3A → 10 → 11 → 2 → 3B → 4–9 und parallel `/write-chapter 2.1` ff. Welche Abschnitte schon gehen, zeigt `uv run python thesis/tools/thesis.py status`.
- Sobald der Datensatz da ist: `/onboard-dataset <name>`.
- Pro Phase: `/implement-phase <n>`. Dieser Workflow erstellt den Plan, wartet auf Freigabe, implementiert, startet das Review-Gate mit den Subagents, lässt einen Decision Record schreiben und schlägt einen Commit vor.
- Bei Fachfragen zwischendurch: `/research <frage>`, z. B. „Welche Imputationsverfahren sind bei MAR-Daten in HR-Datensätzen etabliert?“
- Nach einem Colab-Lauf: `/release-bundle <zip>`, dann `/decision-log Modellauswahl`.
- Am Ende jeder Sitzung: `/handoff`. Die nächste Sitzung beginnt mit „Lies docs/progress.md und mach mit dem nächsten Schritt weiter.“
