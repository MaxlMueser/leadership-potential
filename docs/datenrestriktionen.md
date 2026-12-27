# Datenrestriktionen: Was das Modell lernen darf

**Status: Es liegt noch kein Datensatz vor.** Die Betreuerin stellt ihn bereit. Bis dahin gibt es keine Zuordnung auf echte Spalten, und kein Dokument nennt einen bestimmten Datensatz als gesetzt.

Mit der Betreuerin ist abgestimmt: Voraussichtlich sind nicht alle Variablen aus ihren Vorgaben im Datensatz vorhanden. Das Modell nutzt nur, was dort steht, und kommt den Vorgaben damit so nah wie möglich (R52). **Berechnungslogik des Scores, Frontend und Backend gelten davon unabhängig** und werden nach `kriterienkatalog.md`, `prototyp-vorgaben.md` und `ui-vorgaben.md` umgesetzt.

## 1 Regeln

1. **Nur vorhandene Spalten.** Modell-Features stammen ausschließlich aus Spalten des geladenen Datensatzes oder sind daraus berechnet.
2. **Nichts erfinden.** Fehlende Variablen werden nicht simuliert, geschätzt oder per LLM ergänzt, um eine Vorgabe zu erfüllen. CTGAN vervielfältigt vorhandene Spalten und erzeugt keine neuen Merkmale.
3. **Proxys benennen.** Jede Ersatzvariable steht mit Qualitätsstufe und Begründung in Abschnitt 5 und in `configs/datasets/<name>.yaml`.
4. **Datensätze nicht zusammenführen.** Spalten aus Datensätzen über verschiedene Personen werden nicht kombiniert.
5. **Lücken sichtbar machen.** Eine nicht abgedeckte Variable erscheint in der UI als „nicht im Datensatz“, nie als 0 oder Mittelwert.
6. **Methodik schlägt Nähe.** Eine Variable, die nah an der Vorgabe liegt, aber Leakage verursacht oder sensibel ist, wird kein Feature des Hauptmodells.
7. **Keinen Ersatzdatensatz wählen.** Claude Code schlägt höchstens Optionen vor. Welcher Datensatz verwendet wird, entscheidet der Nutzer mit der Betreuerin.

## 2 Vier getrennte Datenarten

| | Modelldaten | Anwendungsdaten | Demodaten | Technische Dummy-Daten |
|---|---|---|---|---|
| Herkunft | Datensatz der Betreuerin | Eingabe oder Import in der Anwendung | `python -m lp.demo.seed` | `python -m lp.datasets.dummy` |
| Beispiele | Bildung, Schulungen, Zielerreichung | Suchprofile, Maßnahmen, my Voice, Einschätzung durch den Coach | Personen und Maßnahmen für Vorführungen | Zeilen im Wunschschema, Label zufällig |
| Fließt in das ML-Training | ja | nein | nein | nur für Softwaretests |
| Fließt in den Regel-Score | ja | ja, mit Quellenangabe | ja, als „Demodaten“ gekennzeichnet | nur in Tests |
| Darf in die Thesis | ja | nach Einzelfall | nur als gekennzeichneter Screenshot | **nie als Ergebnis** |
| Kennzeichen | – | `source` | `is_demo=true` | `is_dummy=true` |

**Dummy-Daten** halten die Pipeline testbar, solange der Datensatz fehlt. Ihr Label ist unabhängig von den Merkmalen gezogen. Ein AUROC um 0,5 ist deshalb richtig; ein deutlich höherer Wert deutet auf Leakage oder einen Programmierfehler hin. Bundles aus Dummy-Daten tragen `is_dummy=true`, und das Backend aktiviert sie nur mit `ALLOW_DUMMY_MODEL=true`. Eine getrennte Test-Fixture mit eingebautem Signal prüft, ob Modelle überhaupt lernen.

## 3 Wunschschema (kanonische Felder)

Das Schema ist aus den Vorgaben der Betreuerin abgeleitet und gilt sofort für Upload, Datenbank, Regel-Score und UI (`configs/canonical_schema.yaml`). Es ist zugleich die **Datenanfrage an die Betreuerin**.

Priorität: **Muss** = ohne dieses Feld ist das ML-Experiment nicht möglich · **Soll** = zählt in den Score · **Kann** = Anzeige, Filter oder zusätzliche Information.

| Feld | Bedeutung und Skala | Dimension bzw. Zweck | Priorität |
|---|---|---|---|
| `person_id` | pseudonyme ID | Schlüssel | Muss |
| `label` | Zielvariable, 0/1 (siehe Abschnitt 4) | ML-Training | Muss |
| `snapshot_date` | Datum, zu dem die Merkmale erhoben wurden | Leakage-Prüfung | Muss |
| `label_date` | Datum, zu dem das Label feststand | Leakage-Prüfung | Muss |
| `education_level` | höchster Abschluss, geordnet: keiner, Ausbildung, Bachelor, Master/Diplom, Promotion/MBA | development | Soll |
| `trainings` | Schulungen je Thema (KI, MA-Führung, Prozesse, Projektmanagement) oder Anzahl | development | Soll |
| `goal_achievement_pct` | Zielerreichung in Prozent, 0–100 | goal_achievement | Soll |
| `my_voice` | Feedback von Mitarbeitenden, Mittelwert 1–5, mit Anzahl der Antworten | feedback | Soll |
| `n_departments` | Zahl der Abteilungen, in denen die Person eingesetzt war | change_management | Soll |
| `foreign_assignment` | Auslandseinsatz, 0/1 | change_management | Soll |
| `rating_leadership_*` | Einschätzung je Leadership-Kriterium, 1–5 | leadership_skills | Soll |
| `rating_communication_*` | Einschätzung je Kommunikationskriterium, 1–5 | communication | Soll |
| `experience_years` | Berufserfahrung in Jahren | Themengebiet Erfahrung, Feature | Kann |
| `dealership_experience`, `project_lead` | Mitarbeit im Autohaus, Projektleitung, 0/1 | Themengebiet Erfahrung, Feature | Kann |
| `department`, `location`, `level`, `position` | Bereich, Standort, Level, Position | Filter und Anzeige (R4) | Kann |
| `name` | nur in der Anwendung | Anzeige, nie im Training | Kann |
| `gender`, `age_group` | sensibel | nur Fairness-Audit | Kann |

Die Felder sind eine eigene Ableitung aus den Vorgaben, keine wörtliche Vorgabe. Bei der Anfrage auch klären: Zeilenzahl, Zahl der positiven Fälle, Format, erlaubte Verarbeitungsumgebung (lokal, Universität, Cloud), Löschfrist und ob KI-Werkzeuge die Daten oder deren Profil sehen dürfen.

## 4 Anforderungen an die Zielvariable

- Sie bildet Führungspotenzial möglichst direkt ab, z. B. eine spätere Führungsposition oder eine dokumentierte Potenzialeinschätzung. Eine Beförderung ist nur ein Proxy und wird in 4.1 begründet und in 7.2 als Limitation diskutiert.
- Die Merkmale liegen zeitlich **vor** dem Label. Fehlt das Datum, gilt jedes möglicherweise spätere Merkmal als Leakage-Risiko.
- Das Label ist nicht aus denselben Größen berechnet, die auch Feature sind (Zirkelschluss). Das gilt besonders für einen Gesamtscore der Betreuerin.
- Die Zahl der positiven Fälle entscheidet über das Experimentdesign. Bei weniger als 100 positiven Fällen Folds, Modellumfang und Aussagekraft vor dem Lauf neu festlegen (Projektannahme, kein Literaturwert).
- **Ohne Label ist kein überwachtes Lernen möglich.** Dann bleiben Regel-Score, Prototyp und Expertenevaluation; FF2 und FF3 müssen mit der Betreuerin neu gefasst werden. Dieser Fall wird sofort gemeldet.

## 5 Zuordnung Vorgabe → Datensatzspalte

**Leer, bis der Datensatz vorliegt.** Ausgefüllt durch `/onboard-dataset <name>`.

Stufen: **D** = direkt vorhanden · **P** = Proxy, misst nur einen Teil · **–** = nicht vorhanden, nur über Anwendungsdaten.

| Kanonisches Feld | Spalte im Datensatz | Stufe | Rolle | Begründung |
|---|---|---|---|---|
| | | | | |

Rollen: `id`, `feature`, `label`, `sensitive`, `leakage`, `display_only`.

**Typische unzulässige Proxys**

| Verfügbare Spalte | Falsche Deutung |
|---|---|
| Betriebszugehörigkeit | Führungserfahrung |
| aktuelle Abteilung oder Region | Einsatz in mehreren Bereichen |
| Dienstreisen | Auslandseinsatz |
| eigene Arbeitszufriedenheit | Zufriedenheit des Teams |
| Bewertung durch Vorgesetzte | Feedback von Mitarbeitenden (höchstens als Proxy P mit Hinweis) |
| Ergebnis aus dem Auswahlverfahren selbst | Qualifikation vor dem Verfahren (Leakage) |

## 6 Datentor: Vorgehen, sobald der Datensatz da ist

`/onboard-dataset <name>` führt durch diese Schritte. Vorher startet kein vollständiges Experiment.

1. **Erlaubnis klären:** Wer darf die Daten wo verarbeiten, wie lange, und darf ein KI-Werkzeug das Profil lesen? Antwort als Decision Record festhalten.
2. Datei nach `data/raw/<name>/` legen (gesperrt für Claude Code, nicht im Git).
3. Der Nutzer führt `python -m lp.datasets.profile --dataset <name>` aus. Das Profil enthält Spalten, Typen, Fehlquoten und Verteilungen, aber keine Einzelzeilen: Kategorien mit weniger als 5 Fällen werden zusammengefasst, statt Minimum und Maximum stehen das 1. und 99. Perzentil.
4. Je kanonischem Feld die nächstliegende Spalte suchen und Stufe D, P oder – vergeben. Im Zweifel –.
5. Zielvariable gegen Abschnitt 4 prüfen.
6. Zuordnung, Rollen und Abdeckung dem Nutzer vorlegen. **Erst nach Freigabe** Abschnitt 5, `configs/datasets/<name>.yaml`, `configs/criteria.yaml` und Kapitel 4.1 der Thesis ergänzen.
7. Experimentdesign an Zeilenzahl und Klassenverteilung anpassen, dann der volle Lauf.

Abnahme: Ein Test stellt sicher, dass jedes Modell-Feature im Datensatz existiert, eine Rolle hat und nicht `sensitive`, `leakage` oder `display_only` ist.
