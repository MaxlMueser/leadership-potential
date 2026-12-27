---
name: review-gate
description: Qualitätsschranke vor dem Commit – Lint, Tests und parallele Reviews durch code-reviewer, qa-tester und ml-auditor.
argument-hint: "[scope, z. B. src/lp/features oder HEAD~1]"
disable-model-invocation: true
allowed-tools: Read, Grep, Glob, Bash(uv run *), Bash(make test), Bash(make lint), Bash(git status), Bash(git diff *)
---

# Review-Gate

Scope: `$ARGUMENTS` (leer = `git diff HEAD` plus ungetrackte Dateien).

1. `make lint` und `make test` ausführen und Ergebnis festhalten.
2. Parallel starten:
   - `code-reviewer` mit dem Scope,
   - `qa-tester` für die öffentlichen Funktionen im Scope ohne bestehende Tests,
   - `ml-auditor`, wenn der Scope `src/lp/{features,training,synth,evaluation,explain}` berührt.
3. Ergebnisse zusammenführen:

```
GATE: <OPEN | BLOCKED>
Lint: ...   Tests: ...
code-reviewer: <Verdict>   qa-tester: <Ergebnis>   ml-auditor: <Verdict | nicht nötig>
Zu beheben (BLOCKER/MAJOR/FEHLER): ...
Hinweise (MINOR/RISIKO): ...
```

GATE ist OPEN, wenn Lint und Tests grün sind und kein Agent NEEDS CHANGES oder FLAWED meldet. Ändere in diesem Workflow keinen Code; Fixes laufen im Anschluss auf Anweisung.
