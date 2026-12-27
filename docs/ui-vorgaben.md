# UI-Vorgaben: Oberfläche und Design

Quellen: „Tool-Uni“ (Entwurf, Stand 07/2026) = **[TU]**, „Aufbau-Tool“ (Draft, 22.11.2026) = **[AT]**. Beide enthalten Beispielbilder; sie sind hier in Text übersetzt. Zeilen mit **[Annahme]** sind eigene Festlegungen. Technische Umsetzung: Skill `streamlit-ui`.

## 1 Dashboard (R1, R43, R51)

**Kandidatentabelle [TU].** Spalten in dieser Reihenfolge:

| Kandidat | Position | Abteilung | Status |
|---|---|---|---|
| Name oder ID | z. B. Meister | z. B. K-AVO-LG/3 | Ampel |

- **Jede Spalte hat einen Filter** [TU], dazu Standort, Bereich und Level [AT]. Die Filterzeile steht direkt über der Tabelle, in Spaltenreihenfolge [Annahme].
- Der Status ist ein Ampelsymbol mit drei Lampen, dazu Text und Gesamtscore.
- Zusätzliche Spalten: Rang, Gesamtscore, Matching-Score zum gewählten Suchprofil, Abdeckung [AT, Annahme].
- Ein Klick auf eine Zeile öffnet die Einsicht Kandidat/in.
- Position und Level bleiben sichtbar, auch wenn der Datensatz sie nicht enthält; dann steht dort „nicht im Datensatz“.

**Kachelübersicht [AT].** Die Vorlage zeigt ein Raster aus zwei Zeilen mit je drei Kacheln: oben drei Ringdiagramme, unten Balken, Aktivität, Balken. Jede Kachel hat Titelzeile und Symbol. Übertragen auf dieses Tool [Annahme]:

| | links | Mitte | rechts |
|---|---|---|---|
| oben | Ring: Personen je Ampelstatus | Ring: Personen je Abteilung | Ring: Maßnahmen je Status |
| unten | Balken: häufigste Entwicklungsfelder | Letzte Aktivitäten (Upload, Übersteuerung, Maßnahme) | Balken: mittlerer Stand je Themengebiet |

Alle Kacheln reagieren auf die gesetzten Filter. Es ist eine Beispielabbildung; Aufbau übernehmen, Inhalte und Farben nicht kopieren.

**Vergleich [AT, R38].** Zwei bis vier Personen auswählen und Dimensionen nebeneinander als gruppierte Balken zeigen.

## 2 Einsicht Kandidat/in (R2, R44, R45)

- **Kopf:** Name oder ID, Position, Abteilung, Ampel, Gesamtscore, Abdeckung.
- **Stand je Themengebiet [TU]:** Qualifizierung, Erfahrung, Ausbildung, Persönlichkeit und Performance.
  - Ringdiagramm wie in der Vorlage, mit dem Punktwert je Themengebiet.
  - Daneben horizontale Balken 0–100 je Themengebiet. Sie sind die maßgebliche Darstellung, weil ein Ring Anteile zeigt und keinen Erfüllungsgrad [Annahme].
  - Nicht abgedeckte Themengebiete stehen grau mit „nicht im Datensatz“ und Schaltfläche „Einschätzung erfassen“.
- **Kriterien je Themengebiet:** aufklappbare Liste mit Ist, Soll, Quelle (Datensatz, my Voice, Coach) und Datum.
- **Erweiterbar [TU]:** Themengebiete und Kriterien kommen aus `configs/criteria.yaml`. Die UI enthält keine fest verdrahteten Namen oder Anzahlen.
- **KI-Potenzialprognose:** Wahrscheinlichkeit, SHAP-Erklärung und Badge „KI-generiert – die Entscheidung trifft ein Mensch“, optisch getrennt vom Regel-Score.
- **Entwicklung:** Stärken, Entwicklungsfelder, vorgeschlagene Maßnahmen, Übernahme in die Roadmap.
- **Übersteuerung** mit Pflichtbegründung.

## 3 Einsicht Qualistand (R46, R53)

Zeigt den Entwicklungsstand je Themengebiet über die Zeit. Vorlage sind zwei Roadmap-Ansichten aus Jira.

- **Aufbau:** links Liste der Maßnahmen, gruppiert nach Themengebiet; rechts Zeitachse mit Balken.
- **Zeitraum:** Standard 24 Monate [TU], umschaltbar zwischen Monaten und Quartalen.
- **Heute-Linie** senkrecht über alle Zeilen, damit der aktuelle Zeitpunkt sofort erkennbar ist. Schaltfläche „Heute“ springt dorthin.
- **Status:** absolviert, laufend, geplant, offen. Jeder Status hat Farbe **und** Muster oder Symbol. „Offen“ hat noch keinen Termin und steht in einer eigenen Liste unter der Zeitachse.
- **Fortschritt:** schmaler Balken unter jedem Eintrag, Tooltip „2 von 6 erledigt“.
- **Filter** nach Status und Themengebiet.
- **Detailbereich** bei Auswahl: Beschreibung, Status, Format, Anbieter, Zeitraum, Lernpartner, Transferaufgaben, Follow-up, Kommentar, Kalendereintrag.
- **Zwei Sichten:** Mitarbeitende sehen nur die eigene Roadmap (Rolle `employee`); Coach und HR wählen eine Person.

## 4 Weitere Seiten

| Seite | Inhalt | IDs |
|---|---|---|
| Suchprofile | Soll-Werte je Dimension per Schieberegler, optional Gewichte; Ranking nach Profil | R3, R26, R33 |
| Daten-Upload | Datei, Prüfbericht mit verworfenen Spalten, Jobstatus, Upload-Historie | R34, R47 |
| Feedback (my Voice) | aggregierte Werte importieren oder erfassen, Zeitraum, Anzahl der Antworten | R48 |
| Maßnahmen | Trainings, Assessments, Coachings, intern und extern; Erinnerungen, Kalender | R27–R29, R31, R35 |
| Schulungssuche | Vorschläge aus dem Web mit Quelle und Abrufdatum; Freigabe durch HR | R50 |
| Export | XLSX und PPTX mit aktiven Filtern | R30 |
| Modell | aktive Version, Kennzahlen, Fairness, Model Card, Abdeckung der Vorgaben | R10–R12, R24, R52 |
| Administration | Kriterien und Gewichte versioniert, Nutzer, Audit-Log, Löschfristen | R6–R8, R45, R49 |

## 5 Gestaltung

- **Ampel [AT]:** rot 0–59 „kritisch“, gelb 60–84 „neutral mit Auflagen, Empfehlungen“, grün 85–100 „voll erfüllt“. Grau „nicht bewertbar“ bei zu geringer Abdeckung [Annahme A5].
- Eine ruhige Akzentfarbe, neutrale Flächen; Rot, Gelb und Grün sind dem Status vorbehalten [Annahme].
- Farbe nie als einziger Informationsträger, Kontrast mindestens 4,5:1, Bedienung per Tastatur, soweit Streamlit es zulässt (R17).
- Leere Zustände erklären, was fehlt und was zu tun ist.
- Entwicklungsorientierte Sprache: „Entwicklungsfeld“ statt „Schwäche“, „Unterstützungsbedarf“ statt „Risikoführungskraft“.
- Alle UI-Texte Deutsch. Lesbar ab 1280 px Breite.

## 6 Abnahme

1. Alle drei Kernansichten (Dashboard, Kandidat/in, Qualistand) funktionieren mit Demodaten, auch ohne Datensatz und ohne aktives Modell. Dann steht statt der Prognose „Kein Modell aktiv“, Score und Ampel bleiben sichtbar.
2. Ein neues Themengebiet in `criteria.yaml` erscheint ohne Codeänderung in der Einsicht Kandidat/in.
3. Demodaten, KI-Ausgaben und fehlende Werte sind jederzeit als solche erkennbar.
4. Eine Person mit Rolle `employee` kann keine fremden Daten aufrufen, auch nicht über die API.
