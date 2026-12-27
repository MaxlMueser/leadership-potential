# Prototyp-Vorgaben (Anforderungen mit IDs)

Verbindliche Anforderungen der Betreuerin. Quellen:

- **[AT]** „Aufbau-Tool“ (Draft, 22.11.2026) → R1–R42
- **[TU]** „Tool-Uni: Design eines KI Systems zur Führungskräfte Entwicklung“ (Entwurf, Stand 07/2026) → R43–R51, R53
- **[KP]** „Kriterien Profil von Führungskräften“ → R54
- Absprache zur Datenlage → R52

Die IDs sind nachträglich vergeben, damit Commits, Tests, Decision Records und Kapitel 6 darauf verweisen können. „Umfang“ und „Abnahme“ sind Interpretation für den Prototyp. Bei Widersprüchen gilt das neuere Dokument [AT] vor [TU]; Widersprüche stehen in Abschnitt 11.

**Zugehörige Dateien:** `datenrestriktionen.md` (was das Modell lernen darf), `ui-vorgaben.md` (Oberfläche und Design), `kriterienkatalog.md` (Kriterien, Gewichte, Score), `bauplan.md` (Phasen).

**Grundsatz:** Jede Anforderung wird berücksichtigt. Fehlende Daten im Datensatz sind kein Grund, eine Funktion wegzulassen (R52). Den Umfang einer Anforderung ändert nur der Nutzer.

## Legende

- **Umfang**
  - `P` = im Prototyp umgesetzt und getestet
  - `T` = teilweise bzw. vereinfacht umgesetzt (Einschränkung steht dabei)
  - `K` = nur konzeptionell behandelt (Kapitel 5 oder 7), nicht gebaut
- **Phase** = Phase im Bauplan (`docs/bauplan.md`, Abschnitt 11)
- **Commit-Konvention:** `feat(ui): Ranking-Tabelle mit Ampel [R2]`

---

## 1 Ziele des Tools (Z)

Übergeordnete Ziele, gegen die die Evaluation argumentiert. Keine einzelnen Features.

| ID | Ziel laut Vorgabe |
|---|---|
| Z1 | Führungsqualität messbar machen |
| Z2 | Führungskräfte vergleichen |
| Z3 | Entwicklungspotenziale identifizieren |
| Z4 | Stärken und Schwächen aufzeigen |
| Z5 | Managemententscheidungen unterstützen |
| Z6 | Individuelle Entwicklungspläne ableiten |
| Z7 | Erfolgreiche Führungskräfte automatisch identifizieren |
| Z8 | Entwicklungspotenzial vorhersagen |
| Z9 | Risikoführungskräfte erkennen |
| Z10 | Handlungsempfehlungen generieren |

Hinweis zu Z7 und Z9: Wegen R25 („Personalentscheidungen nicht allein automatisiert“) bedeutet „automatisch identifizieren“ im Prototyp immer: automatisch **vorschlagen**, Entscheidung durch einen Menschen.

---

## 2 Benutzeroberfläche (Frontend)

| ID | Anforderung | Umfang | Phase | Abnahme |
|---|---|---|---|---|
| R1 | Dashboard mit Ranking und Visualisierungen | P | 11 | Ranking-Tabelle sortiert nach Gesamtscore, mit Ampel und mindestens einer Verteilungsgrafik |
| R2 | Zweiter Schritt: Detailansicht je Kandidat | P | 10, 11 | Detailseite mit Soll-Ist-Profil, Matching-Score, Prognose, SHAP-Erklärung, Lücken, Maßnahmen |
| R3 | Einfaches Eingeben von Suchprofilen | P | 10, 11 | Suchprofil anlegen, bearbeiten, löschen; Ranking lässt sich nach Suchprofil berechnen |
| R4 | Filterfunktionen (Standort, Bereich, Level usw.) | T | 10, 11 | Filter Bereich = `department`, Standort = `location`, Level = `level`, Position = `position`. Fehlt ein Feld im Datensatz, bleibt der Filter sichtbar und nutzt die Angaben aus dem Upload |

---

## 3 Technische Anforderungen

| ID | Anforderung | Umfang | Phase | Abnahme |
|---|---|---|---|---|
| R5 | Datensicherheit: Verschlüsselung | T | 10, 12 | Passwörter mit Argon2 gehasht, JWT signiert, Secrets nur über `.env`. TLS und Verschlüsselung der Datenbank im Ruhezustand nur konzeptionell |
| R6 | Rollen- und Rechtekonzept | P | 10 | Rollen hr_admin, coach (Coach oder Führungskraft), data_scientist, employee (nur eigene Daten); serverseitig geprüft; Test für verbotenen Zugriff je Rolle |
| R7 | Protokollierung | P | 10 | Audit-Log für jeden Zugriff auf Personendaten und jede Übersteuerung |
| R8 | EU-Hosting und Löschfristen für sensible Beurteilungsdaten | K / T | 10 | Löschfrist als konfigurierbarer Wert plus Lösch-Endpunkt. EU-Hosting konzeptionell (Kapitel 7) |
| R9 | Cloud- oder On-Premise-Betrieb (eigener oder externer Server) | T | 12 | Betrieb mit `docker compose` auf beliebigem Server; Betriebsoptionen in Kapitel 5 diskutiert |
| R10 | KI-Qualität: Modell vor dem Piloten auf Genauigkeit prüfen | P | 4, 5 | Nested CV, AUROC und PR-AUC mit Konfidenzintervallen, Kalibrierung, Vergleich mit Regel-Score |
| R11 | KI-Qualität: Modell auf Verzerrungen prüfen | P | 5 | Fairness-Kennzahlen (z. B. Demographic Parity Difference, Equalized Odds) für gender und Altersgruppen |
| R12 | Zweck, Daten und Grenzen dokumentieren | P | 8, 12 | Model Card und Datasheet in `docs/`, im Bundle enthalten und in der UI sichtbar |
| R13 | Transparenz: KI-Ausgaben kennzeichnen | P | 10, 11 | Jede KI-Ausgabe mit `ai_generated=true` und sichtbarem Hinweis in der UI |
| R14 | Aufsicht: Prüfung und Korrektur durch Coach oder Führungskraft technisch verankern | P | 10, 11 | Übersteuerung mit Pflichtbegründung, gespeichert und im Audit-Log |
| R15 | Integration: Anbindung an HR-System und Lernplattform | K / T | 1, 10 | Import per CSV/XLSX über Dataset-Adapter als Stellvertreter. Echte Schnittstellen zu SAP oder Workday konzeptionell |
| R16 | Single Sign-on | K | – | Konzeptionell (z. B. OIDC); im Prototyp lokaler Login |
| R17 | Barrierefreiheit | T | 11 | Ampel nicht nur über Farbe, sondern auch als Text bzw. Symbol; Kontrast geprüft |
| R18 | Support und Monitoring im Pilot | T | 10, 12 | Healthcheck-Endpunkt, strukturierte Logs, Modellseite mit aktiver Version |

---

## 4 Rechtliche Anforderungen

Rechtliche Anforderungen werden im Prototyp nur so weit technisch umgesetzt, wie es sinnvoll prüfbar ist. Die rechtliche Würdigung gehört in Kapitel 2 und 7 der Arbeit.

| ID | Anforderung | Umfang | Phase | Abnahme |
|---|---|---|---|---|
| R19 | Datenschutz: Rechtsgrundlage, Zweckbindung, Datenminimierung | T | 2, 10 | Sensible Merkmale (gender, age) nicht als Modell-Features, nur für das Fairness-Audit. Nicht benötigte Spalten werden beim Upload verworfen, nicht gespeichert und im Prüfbericht genannt |
| R20 | Datenschutz-Folgenabschätzung für 360°-Daten und KI-Textanalyse | K | – | Konzeptionell; im Prototyp keine 360°- und keine Textdaten |
| R21 | KI-Verordnung: KI-Kompetenz sichern; KI-Leistungsbewertung kann Hochrisiko sein | K / T | 11 | Hinweistexte und Model Card in der UI; Einordnung als Hochrisiko-System in Kapitel 2 und 7 |
| R22 | KI-Verordnung: keine Emotionserkennung am Arbeitsplatz | P | alle | Keine Video-, Audio- oder Gesichtsdaten; als Negativtest im Schema verankert |
| R23 | Mitbestimmung: Betriebsrat früh einbinden (Beurteilungsgrundsätze, Überwachungstechnik, KI-Einsatz, Bildungsmaßnahmen) | K | – | Konzeptionell; Audit-Log und Rollenkonzept als technische Grundlage |
| R24 | Fairness: Diagnostik und KI-Empfehlungen dürfen nicht benachteiligen | P | 5, 11 | Fairness-Audit wie R11; Ergebnis auf der Modellseite sichtbar |
| R25 | Personalentscheidungen nicht allein automatisiert treffen, sondern menschlich bzw. hybrid entscheiden | P | 10, 11 | Keine automatische Entscheidung im System; nur Ranking und Empfehlung plus Übersteuerung (siehe R14) |

---

## 5 Inhaltliche Anforderungen

| ID | Anforderung | Umfang | Phase | Abnahme |
|---|---|---|---|---|
| R26 | Bedarf und Rollenprofil: Entwicklung startet mit Bedarfsanalyse und Rollenprofil; Ziele konkret, beobachtbar, messbar | P | 3, 11 | Suchprofil (R3) ist das Rollenprofil; jedes Kriterium mit messbarem Zielwert |
| R27 | Praxis und Feedback: mehrere Lernformate, Übung mit Feedback, über die Zeit verteilt, mit Präsenzanteilen | T | 10, 11 | Maßnahmen mit Pflichtfeld Format (Präsenz, online, hybrid), Zeitraum und Feedbacktermin |
| R28 | Transfer im Arbeitsumfeld: Vorgesetzte und Lernpartner unterstützen; Transferaufgaben und Follow-ups fest eingeplant | T | 10, 11 | Maßnahme kann Lernpartner und Follow-up-Termin enthalten; Follow-up erscheint als Erinnerung (R31) |
| R29 | Motivation und Wirkung: Autonomie, Kompetenz und Verbundenheit stärken; Wirkung auf vier Ebenen messen | K / T | 10 | Feld für Wirkungsmessung je Maßnahme nach vier Ebenen; Auswertung konzeptionell |
| R30 | Export nach XLS / PPT: freigegebene Tabellen und Programmdaten in .xlsx; aktuelle Filter und Umfang übernehmen; Werte, Datum und Spaltenüberschriften weiterverarbeitbar | P | 10, 11 | XLSX-Export übernimmt aktive Filter; Zahlen als Zahlen, Datum als Datum; Schutz gegen Formel-Injection; PPTX-Export mit Ranking-Folie |
| R31 | Erinnerungen und Kalender: konfigurierbare Erinnerungen und Kalendereinträge für Lerntermine und selbst gesetzte Aufgaben | P | 10, 11 | ICS-Datei je Maßnahme bzw. Aufgabe; Vorlaufzeit der Erinnerung einstellbar |

---

## 6 Datenerfassung

Die Vorgabe sieht die Datenerfassung künftig individuell je Unternehmen vor.

| ID | Anforderung | Umfang | Phase | Abnahme |
|---|---|---|---|---|
| R32 | Erfassung von Kompetenzprofilen der Führungskräfte | T | 1, 10 | Kompetenzprofil entsteht aus den Upload-Daten über `configs/criteria.yaml`; manuelle Erfassung einzelner Personen optional |
| R33 | Eingabe von Soll-Profilen bzw. Suchprofilen | P | 10, 11 | Siehe R3 |
| R34 | Import von Daten, z. B. aus HR-Systemen (SAP, Workday); Daten kommen vom Unternehmen | T | 1, 10 | CSV/XLSX-Upload mit Validierung gegen das Schema und Fehlerbericht; neuer Datensatz = neuer Adapter plus YAML |
| R35 | Verwaltung von Entwicklungsmaßnahmen (intern, extern), Trainings und Assessments | P | 10, 11 | CRUD für Maßnahmen mit Typ (Training, Assessment, Coaching), Anbieter (intern, extern) und Zuordnung zu Kriterien |

---

## 7 Reifegradmodell

Das Reifegradmodell gliedert den Prototyp. Jede Stufe baut auf der vorigen auf.

| ID | Stufe laut Vorgabe | Umfang | Phase | Abnahme |
|---|---|---|---|---|
| R36 | Stufe 1: automatischer Soll-Ist-Abgleich | P | 3 | Je Person und Kriterium: Ist-Wert, Soll-Wert aus dem Suchprofil, Abweichung |
| R37 | Stufe 2: automatisches Ranking und Berechnung eines Matching-Scores | P | 3 | Gewichteter Gesamtscore 0–100 gemäß `docs/kriterienkatalog.md`; Unit-Test mit Handrechnung |
| R38 | Stufe 3: Dashboard mit Vergleichen und Ranking der Kandidaten | P | 11 | Siehe R1 und R2; Vergleich von mindestens zwei Personen nebeneinander |
| R39 | Stufe 4: KI-gestützte Potenzialanalyse, Empfehlung geeigneter Kandidaten, inklusive Empfehlung offener Schulungen und Entwicklungen (GAP-Analyse) | P | 4–8, 10, 11 | ML-Prognose mit SHAP; Lückenanalyse ordnet jeder Lücke passende Maßnahmen aus R35 zu |

---

## 8 Berechnungslogik

| ID | Anforderung | Umfang | Phase | Abnahme |
|---|---|---|---|---|
| R40 | Gesamtscore als gewichtete Summe der Dimensionen gemäß Berechnungsbeispiel (Gewichte siehe `docs/kriterienkatalog.md`, Abschnitt 1) | P | 3 | Gewichte in `configs/criteria.yaml`; Summe der Gewichte = 1,0 wird beim Laden geprüft |
| R41 | Ergebnis als Punktwert und Ranking (Beispiel: A = 92, B = 87, C = 79 → Rang 1, 2, 3) | P | 3, 11 | Test reproduziert ein Beispiel-Ranking mit drei Personen |
| R42 | Ampel: kritisch 0–59 %, neutral mit Auflagen und Empfehlungen 60–84 %, voll erfüllt 85–100 % | P | 3, 11 | Grenzwerte konfigurierbar; Tests an den Grenzen 59/60 und 84/85 |

---

## 9 Ergänzende Anforderungen aus „Tool-Uni“

| ID | Anforderung | Umfang | Phase | Abnahme |
|---|---|---|---|---|
| R43 | Dashboard-Tabelle mit Kandidat, Position, Abteilung, Status (Ampel); alle Themen mit Filter | P | 11 | Filter je Spalte; Details in `ui-vorgaben.md`, Abschnitt 1 |
| R44 | Einsicht Kandidat/in: aktueller Stand je Themengebiet (Qualifizierung, Erfahrung, Ausbildung, Persönlichkeit; dazu Performance) | P | 3, 10, 11 | Wert je Themengebiet mit Abdeckung und Quelle |
| R45 | Themengebiete müssen um neue Kriterien erweiterbar sein | P | 3, 11 | Test: neues Kriterium und neues Themengebiet nur über `configs/criteria.yaml` |
| R46 | Einsicht Qualistand: Entwicklungsstand über z. B. 2 Jahre; aktueller Zeitpunkt, absolvierte, geplante und offene Schulungen erkennbar | P | 10, 11 | Roadmap mit Heute-Linie; Details in `ui-vorgaben.md`, Abschnitt 3 |
| R47 | System kann immer mit neuen Daten gefüttert werden | P | 10, 11 | Wiederholter Upload aktualisiert Personen über die ID; Historie bleibt; gleicher Upload zweimal erzeugt keine Dubletten |
| R48 | Feedback (my Voice) fließt in die Einschätzung und ins Endergebnis ein | P | 3, 10, 11 | my-Voice-Wert ersetzt den Proxy in der Dimension Feedback; Gesamtscore ändert sich nachvollziehbar. Nur aggregierte Werte ab 5 Antworten (Annahme). Die ML-Prognose bleibt unverändert |
| R49 | Ständige Aktualisierung durch Dazulernen und Anpassung der Anforderungen an Führungskräfte | T | 13 | Kontrolliertes Nachtraining: neue Daten mit Label → Notebook → Vergleich mit aktivem Modell → Freigabe durch einen Menschen. Kein selbstständiges Lernen im Betrieb. Kriterien und Gewichte sind versioniert |
| R50 | Verbindung zum WWW: neue relevante Formate und Schulungen für Führungskräfte aufzeigen | T | 13 | Suche je Entwicklungsfeld, Treffer mit URL und Abrufdatum, Übernahme erst nach Freigabe. Suchanfragen enthalten nur Themen, nie Personendaten. Ohne Netz oder Schlüssel klare Meldung statt erfundener Treffer |
| R51 | Dashboard-Aufbau nach Beispielabbildung [AT]: Kachelraster mit Ring- und Balkendiagrammen und Aktivitäten | P | 11 | `ui-vorgaben.md`, Abschnitt 1 |
| R53 | Mitarbeitende sehen den eigenen Entwicklungsstand | P | 10, 11 | Rolle `employee`; Test: Zugriff auf fremde Person ergibt 403 |

Datenschutz, DSGVO, Richtlinien und Voraussetzungen nennt [TU] ebenfalls; sie sind über R5–R8 und R19–R25 abgedeckt.

---

## 10 Datenlage und Kriterienprofil

| ID | Anforderung | Umfang | Phase | Abnahme |
|---|---|---|---|---|
| R52 | Das Modell nutzt nur Variablen, die im Datensatz vorhanden sind, und kommt den Vorgaben so nah wie möglich | P | 1, 2, 8 | Zuordnung in `datenrestriktionen.md`, Abschnitt 5 nach dem Datentor vollständig; Test verhindert Features ohne Datenquelle; Abdeckung in Model Card und UI |
| R54 | Kriterienprofil [KP] mit Hard Facts, Soft Skills und Kompetenzfeldern moderner Führung | P | 3, 11 | Alle Kriterien in `configs/criteria.yaml`, auch ohne Datensatzspalte; Einschätzung durch den Coach erfassbar |

---

## 11 Offene Punkte zur Klärung mit der Betreuerin

Bis zur Klärung gilt jeweils die Annahme. Nicht eigenmächtig anders entscheiden.

1. **Zielerreichung:** Die Gewichtstabelle führt sie mit 15 % (Summe 100 %), die Beispielformel nicht (Summe 85 %). Außerdem weichen die Namen ab („MA-Entwicklung“, „Teamzufriedenheit“). Annahme: Zielerreichung zählt mit, gleiche Dimensionen.
2. **Zwei Gliederungen:** [TU] gliedert nach fünf Themengebieten, [AT] nach sechs gewichteten Dimensionen. Annahme: Die Dimensionen bestimmen den Score, die Themengebiete die Darstellung je Person.
3. **Kreisdiagramm in [TU]:** Die Werte 10, 40, 25 und 35 ergeben 110. Annahme: Es sind Punktwerte, keine Prozentanteile.
4. **Fehlende Dimensionen:** Der Datensatz liegt noch nicht vor und deckt voraussichtlich nicht alle Dimensionen ab. Annahme: Gewichte hochrechnen und Abdeckung anzeigen (`kriterienkatalog.md`, Abschnitt 4).
5. **my Voice:** Welche Skala und welches Exportformat hat das Feedback beim Praxispartner? Annahme: Mittelwert 1–5.
6. **Position und Level:** Liefert der Praxispartner diese Merkmale?
7. **Abgrenzung:** Bestätigung, dass Anforderungen mit `K` (R16, R20, R23) konzeptionell behandelt werden dürfen.
8. **Datensatz:** Zielvariable, Zeilenzahl, Format, Datum von Merkmalen und Label sowie erlaubte Verarbeitungsumgebung (`datenrestriktionen.md`, Abschnitte 3 und 4). Ohne Zielvariable ist kein überwachtes Lernen möglich.
9. **Verrechnung in Dimensionen:** Change-Management (Annahme A7), Stufenwerte der Abschlüsse und Schulungsreferenz (Annahme A8) sind eigene Setzungen.
10. **KI-Nutzung beim Schreiben:** Schriftlich klären, ob und in welchem Umfang KI-Entwürfe für den Thesis-Text zulässig sind und wie sie zu kennzeichnen sind (`thesis/ki-nutzung.md`).
