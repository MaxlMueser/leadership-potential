# Kriterienkatalog Führungskräfte

Quellen:

- Abschnitt 1 (Bewertungsdimensionen und Gewichte): Vorgabedokument der Betreuerin „Aufbau-Tool“ (22.11.2026), Abschnitt 4 „Berechnungsbeispiel“.
- Abschnitt 2 (Kriterienprofil): Vorgabedokument „Kriterien Profil von Führungskräften“; Abschnitt 2.4 (Themengebiete): Vorgabedokument „Tool-Uni“.
- Abschnitt 3 (Operationalisierung): Vorschläge aus dem Dokument „Technische Details Masterarbeit“. Das sind **Vorschläge, keine Vorgaben**.
- Abschnitte 4 bis 6 (Score mit unvollständigen Daten, Regeln, Konfiguration): eigene Festlegungen. Annahmen sind gekennzeichnet und werden im Decision Log begründet.

Dieses Dokument ist die fachliche Grundlage für `configs/criteria.yaml` (Phase 3) und für die Lückenanalyse (R39). Anforderungs-IDs beziehen sich auf `docs/prototyp-vorgaben.md`.

---

## 1 Bewertungsdimensionen und Gewichte (Vorgabe)

Diese sechs Dimensionen bilden den Gesamtscore (R40).

| Schlüssel | Dimension laut Vorgabe | Gewicht |
|---|---|---|
| `leadership_skills` | Leadership Skills, Fähigkeiten | 30 % |
| `development` | Führungskraftentwicklung / Ausbildung (Studium, Ausbildungen, Schulungen, Innovationen etc.) | 20 % |
| `feedback` | Feedback von Mitarbeitern und Teams (Mitarbeiterfeedback entspricht Performance der Führungskraft) | 15 % |
| `goal_achievement` | Zielerreichung (100 % → 15 Punkte, 50 % → 8 Punkte) | 15 % |
| `change_management` | Change-Management (Einsatz in mindestens 3 Abteilungen, Auslandseinsatz) | 10 % |
| `communication` | Kommunikation in Richtung Mitarbeiter und aktives Zuhören | 10 % |
| | **Summe** | **100 %** |

**Formel:** Jede Dimension wird auf 0–1 normiert. Dann gilt:

```
Gesamtscore = 100 × (0,30·leadership_skills + 0,20·development + 0,15·feedback
                     + 0,15·goal_achievement + 0,10·change_management + 0,10·communication)
```

**Ampel (R42):**

| Bereich | Bedeutung | Farbe |
|---|---|---|
| 0–59 | kritisch | rot |
| 60–84 | neutral mit Auflagen und Empfehlungen | gelb |
| 85–100 | voll erfüllt | grün |

**Annahme A1:** Die Beispielformel in der Vorgabe nennt Zielerreichung nicht und verwendet die Bezeichnungen „MA-Entwicklung“ und „Teamzufriedenheit“. Festgelegt wird: Zielerreichung gehört dazu, damit die Gewichte 100 % ergeben, und die Bezeichnungen meinen dieselben Dimensionen wie die Tabelle. Das ist mit der Betreuerin zu klären (siehe `prototyp-vorgaben.md`, Abschnitt 11).

**Annahme A2:** Zielerreichung „100 % → 15 Punkte, 50 % → 8 Punkte“ wird linear gelesen: Der normierte Wert entspricht dem Zielerreichungsgrad (0,5 → 7,5 Punkte, gerundet 8).

---

## 2 Kriterienprofil von Führungskräften (Vorgabe)

Das Profil dient als Grundlage für Suchprofile (R3, R26), die Lückenanalyse und die Zuordnung von Entwicklungsmaßnahmen (R35). Die Anteile 30 % / 70 % beziehen sich laut Vorgabe auf die **Maßnahmen in den ersten Jahren**, nicht auf die Score-Gewichte aus Abschnitt 1.

### 2.1 Hard Facts (30 % der Maßnahmen in den ersten Jahren)

| Schlüssel | Kriterium | Dimension (Abschnitt 1) |
|---|---|---|
| `hf_education` | Höchster Bildungsabschluss | development |
| `hf_experience` | Berufserfahrung, Arbeitszeugnisse | keine (siehe Abschnitt 6) |
| `hf_expertise` | Fachliche Expertise im jeweiligen Arbeitsgebiet | leadership_skills |
| `hf_strategy` | Strategisches Denken und Planung | leadership_skills |
| `hf_project_mgmt` | Projektmanagement | leadership_skills |
| `hf_business` | Betriebswirtschaftliche Kenntnisse (Budgetierung, Kennzahlen, Controlling) | leadership_skills |
| `hf_decision` | Entscheidungsmanagement | leadership_skills |
| `hf_change` | Veränderungsmanagement (Change-Management) | change_management |
| `hf_digital` | Digitale Kompetenzen und Technologieverständnis | development |
| `hf_process` | Prozessmanagement und Organisation | leadership_skills |
| `hf_law` | Arbeits- und unternehmensrechtliche Grundkenntnisse | development |
| `hf_presentation` | Präsentations- und Moderationstechniken | communication |

### 2.2 Soft Skills (70 % der Maßnahmen in den ersten Jahren)

| Schlüssel | Kriterium | Teilaspekte laut Vorgabe | Dimension (Abschnitt 1) |
|---|---|---|---|
| `ss_social` | Soziale Kompetenz | Kommunikationsfähigkeit, aktives Zuhören, Empathie, Konfliktfähigkeit, Teamfähigkeit, Netzwerke | communication |
| `ss_personal` | Persönliche Kompetenzen | Selbstreflexion, Authentizität, Verantwortungsbewusstsein, Belastbarkeit/Resilienz, Entscheidungsstärke, Selbstorganisation | leadership_skills |
| `ss_leadership` | Führungskompetenz | Motivation von Mitarbeitenden, Delegationsfähigkeit, Mitarbeiterentwicklung und Coaching, Vertrauensaufbau, Vorbildfunktion, Feedback geben und annehmen | leadership_skills |

### 2.3 Kompetenzfelder moderner Führung

| Schlüssel | Kompetenzfeld | Dimension (Abschnitt 1) |
|---|---|---|
| `mf_eq` | Emotionale Intelligenz | communication |
| `mf_agility` | Agilität und Anpassungsfähigkeit | change_management |
| `mf_innovation` | Innovationsfähigkeit | development |
| `mf_diversity` | Diversity- und Inklusionskompetenz | leadership_skills |
| `mf_remote` | Digitale Führung auf Distanz | leadership_skills |
| `mf_psych_safety` | Förderung psychologischer Sicherheit im Team (Coach) | feedback |

### 2.4 Themengebiete der Einsicht Kandidat/in (R44, R45)

Themengebiete gliedern die **Darstellung** je Person, die Dimensionen aus Abschnitt 1 bestimmen den **Score**. Jedes Kriterium hat genau ein Themengebiet und höchstens eine Dimension.

| Themengebiet | Kriterien laut Vorgabe „Tool-Uni“ | Weitere Kriterien aus 2.1–2.3 |
|---|---|---|
| `qualifizierung` | KI-Schulung, MA-Führung, Prozessschulung, Projektmanagement | hf_project_mgmt, hf_process, hf_digital, hf_law, hf_business, hf_presentation, mf_innovation, mf_remote |
| `erfahrung` | Mitarbeit im Autohaus, Auslandsaufenthalte, Projektleitung, Einsatz in verschiedenen Bereichen | hf_experience, hf_change, mf_agility, mf_diversity |
| `ausbildung` | Schulabschluss, Berufsabschluss, Studium (BA/MA) | hf_education |
| `persoenlichkeit` | Entscheidungsfähig, resilient, kommunikativ, Konfliktfähigkeit, Fachwissen, Motivator | hf_expertise, hf_strategy, hf_decision, ss_social, ss_personal, ss_leadership, mf_eq, mf_psych_safety |
| `performance` | my Voice | Zielerreichung |

Wert eines Themengebiets = 100 × Mittelwert der vorhandenen, auf 0–1 normierten Kriterien. Ohne vorhandenes Kriterium gibt es keinen Wert.

Die Spalte „Dimension“ ist eine eigene Zuordnung (**Annahme A3**). Die Vorgabe ordnet die Kriterien den Score-Dimensionen nicht ausdrücklich zu.

---

## 3 Operationalisierung (Vorschlag, keine Vorgabe)

Kurzfassung der Vorschläge aus „Technische Details Masterarbeit“. Sie gelten nur, soweit der Datensatz solche Angaben enthält (siehe `datenrestriktionen.md`).

| Kriterium | Messbarer Indikator (Vorschlag) | Skala |
|---|---|---|
| `hf_education` | Stufen: Ausbildung (1), Bachelor (2), Master/Diplom (3), Promotion/MBA (4) | ordinal, auf 0–1 normiert |
| `hf_experience` | Berufsjahre gesamt und in Führung; Score der Zeugnis-Schlussformel | stetig |
| `hf_project_mgmt` | Zertifikate (PMP, PRINCE2, Scrum Master, IPMA); Zahl und Größe geleiteter Projekte | binär + stetig |
| `hf_business` | BWL-Abschluss oder Weiterbildung; Budget- bzw. P&L-Verantwortung | binär + stetig |
| `hf_change` | Transformationsprojekte (Restrukturierung, Post-Merger-Integration usw.) | stetig 0–1 |
| `ss_social` | Lexikon-Score in Zeugnissen; Beobachtungs-Score im Interview (1–5); Big Five Verträglichkeit | Likert 1–5 |
| `ss_personal` | Big Five Gewissenhaftigkeit und emotionale Stabilität; Situational Judgement Test (SJT) | Likert bzw. stetig |
| `ss_leadership` | Items zu transformationaler Führung; Führungsspanne; Mentoring-Rollen; 360°-Feedback | stetig |
| `mf_eq` | Standardisierter EQ-Test (z. B. TEIQue-Kurzform) | stetig |
| `mf_psych_safety` | Psychological Safety Scale nach Edmondson, adaptiert | stetig 0–1 |

**Kritischer Hinweis für die Arbeit:** Textanalyse von Zeugnissen und Persönlichkeitsfragebögen berühren R20 (Datenschutz-Folgenabschätzung) und R21 (KI-Verordnung). Emotionserkennung ist nach R22 ausgeschlossen. Diese Indikatoren werden daher im Prototyp nicht umgesetzt, sondern in Kapitel 7 als Erweiterung diskutiert.

---

## 4 Score berechnen (Annahmen A4, A5, A7, A8)

Der Score wird auf den **kanonischen Feldern** aus `datenrestriktionen.md`, Abschnitt 3 berechnet. Er funktioniert ohne Datensatz mit Anwendungsdaten. Sobald ein Datensatz vorliegt, ändert sich nur die Herkunft der Werte, nicht die Logik.

| Dimension | Kanonische Felder | Normierung auf 0–1 |
|---|---|---|
| `leadership_skills` | `rating_leadership_*` | Mittelwert der vorhandenen Einschätzungen, dann (Wert − 1) / 4 |
| `development` | `education_level`, `trainings` | Mittelwert der vorhandenen Werte. Abschluss: keiner 0,0 / Ausbildung 0,25 / Bachelor 0,5 / Master oder Diplom 0,75 / Promotion oder MBA 1,0. Schulungen: min(Anzahl / Referenz, 1) |
| `feedback` | `my_voice` | (Wert − 1) / 4 |
| `goal_achievement` | `goal_achievement_pct` | min(Prozent / 100, 1) (Annahme A2) |
| `change_management` | `n_departments`, `foreign_assignment` | Mittelwert aus min(Abteilungen / 3, 1) und Auslandseinsatz (0 oder 1); fehlt ein Wert, zählt der andere allein |
| `communication` | `rating_communication_*` | Mittelwert der vorhandenen Einschätzungen, dann (Wert − 1) / 4 |

**Annahme A4:** Fehlende Dimensionen werden nicht geschätzt. Ihre Gewichte werden auf die vorhandenen verteilt (Hochrechnung auf 1,0).

**Annahme A7:** Die Vorgabe nennt für Change-Management „Einsatz in mindestens 3 Abteilungen, Auslandseinsatz“, aber keine Verrechnung. Festgelegt wird die gleiche Gewichtung beider Teile.

**Annahme A8:** Die Stufenwerte der Abschlüsse und die Schulungsreferenz sind eigene Setzungen. Die Referenz ist ohne Datensatz 5 Schulungen; danach gilt das 95. Perzentil der Trainingsdaten.

A7 und A8 sind mit der Betreuerin zu klären (siehe `prototyp-vorgaben.md`, Abschnitt 11).

**Abdeckung (A5):** Anteil der Gewichte, für die ein Wert vorliegt.

| Abdeckung | Anzeige |
|---|---|
| unter 50 % | grau „nicht bewertbar“, kein Rang |
| 50 % bis unter 80 % | Ampel mit Zusatz „vorläufig“ |
| ab 80 % | Ampel ohne Zusatz |

Die Grenzen sind konfigurierbar. my Voice und Einschätzungen ändern den Gesamtscore, nie die ML-Prognose.

### 4.1 Rechenbeispiele (verbindliche Unit-Tests)

**Beispiel 1, volle Abdeckung:**

| Dimension | Eingabe | Normiert | Gewicht | Punkte |
|---|---|---|---|---|
| leadership_skills | Einschätzung 4,2 | 0,800 | 30 | 24,00 |
| development | Master (0,75), 3 von 5 Schulungen (0,60) | 0,675 | 20 | 13,50 |
| feedback | my Voice 4,0 | 0,750 | 15 | 11,25 |
| goal_achievement | 90 % | 0,900 | 15 | 13,50 |
| change_management | 2 Abteilungen (0,667), Ausland ja (1) | 0,833 | 10 | 8,33 |
| communication | Einschätzung 4,0 | 0,750 | 10 | 7,50 |
| **Gesamtscore** | | | **100** | **78,08 → 78, gelb** |

**Beispiel 2, Lücken:** Dieselbe Person ohne leadership_skills und change_management. Abdeckung 60 %, Score = (13,50 + 11,25 + 13,50 + 7,50) / 0,60 = 76,25 → **76, gelb, „vorläufig“**.

**Beispiel 3, Matching:** Person aus Beispiel 1, Suchprofil mit Soll 0,8 in allen Dimensionen. Lücken: development 0,125, feedback 0,05, communication 0,05, sonst 0. Matching-Score = 100 × (1 − (0,20·0,125 + 0,15·0,05 + 0,10·0,05)) = **96,25**. Kein Entwicklungsfeld, weil jede Lücke unter 0,2 liegt.

**Baseline für den Modellvergleich:** Der Regel-Score in der Evaluation nutzt nur Datensatzspalten, keine Anwendungsdaten, und wird auch unter 50 % Abdeckung berechnet. Fehlt jeder Wert, gilt der Median des Trainingsfolds.

**Prüfung nach dem Datentor:** Verteilung der Ampelstufen auf den Trainingsdaten berichten. Liegen über 90 % der Personen in einer Stufe, dem Nutzer melden und nicht still nachjustieren.

---

## 5 Regeln für Suchprofile und Lückenanalyse

- **Suchprofil (R3, R26):** Ein Suchprofil legt je Dimension einen Soll-Wert zwischen 0 und 1 fest. Optional passt es die Gewichte an; die Summe muss 1,0 bleiben.
- **Soll-Ist-Abgleich (R36):** Lücke = max(0, Soll − Ist) je Dimension.
- **Matching-Score (R37):** 100 × (1 − gewichtete Summe der Lücken) über die abgedeckten Dimensionen, Gewichte wie in Abschnitt 4 hochgerechnet. Er wird getrennt vom Gesamtscore aus Abschnitt 1 angezeigt.
- **Lückenanalyse (R39):** Jede Dimension mit einer Lücke ≥ 0,2 gilt als Entwicklungsfeld. Ihm werden Maßnahmen aus der Maßnahmenverwaltung (R35) zugeordnet, deren Kriterien zu dieser Dimension gehören (Abschnitt 2).
- **Formulierung (Design-Regel Human-in-the-Loop):** Lücken heißen „Entwicklungsfeld“, hohe Werte „Stärke“. Wertende Begriffe über die Person werden vermieden.
- **Schwellenwert:** 0,2 ist eine Annahme (A6) und konfigurierbar. Die Sensitivität wird in Kapitel 6.1 geprüft.

---

## 6 Skizze für `configs/criteria.yaml`

```yaml
version: 1
dataset: null                   # wird durch /onboard-dataset gesetzt
traffic_light: {critical_max: 59, neutral_max: 84}   # Score vor dem Vergleich auf ganze Zahl runden
coverage: {min_rated: 0.5, min_final: 0.8}
gap_threshold: 0.2
my_voice: {scale: [1, 5], min_responses: 5}
clusters:                       # Reihenfolge = Reihenfolge in der UI, beliebig erweiterbar
  qualifizierung:  {label: "Qualifizierung"}
  erfahrung:       {label: "Erfahrung"}
  ausbildung:      {label: "Ausbildung"}
  persoenlichkeit: {label: "Persönlichkeit"}
  performance:     {label: "Performance"}
dimensions:
  leadership_skills: {weight: 0.30}
  development:       {weight: 0.20}
  feedback:          {weight: 0.15}
  goal_achievement:  {weight: 0.15}
  change_management: {weight: 0.10}
  communication:     {weight: 0.10}
criteria:                       # Auszug; alle Kriterien aus Abschnitt 2 anlegen, auch mit source: manual
  hf_education:
    label: "Höchster Bildungsabschluss"
    cluster: ausbildung
    dimension: development
    source: education_level
    norm: {type: map, map: {none: 0.0, vocational: 0.25, bachelor: 0.5, master: 0.75, doctorate_mba: 1.0}}
  q_trainings:
    label: "Schulungen"
    cluster: qualifizierung
    dimension: development
    source: trainings
    norm: {type: ratio, reference: 5, cap: 1.0}   # nach dem Datentor: P95, nur auf Trainingsdaten bestimmt
  perf_feedback:
    label: "my Voice"
    cluster: performance
    dimension: feedback
    source: my_voice
    norm: {type: linear, min: 1, max: 5}
  perf_goals:
    label: "Zielerreichung"
    cluster: performance
    dimension: goal_achievement
    source: goal_achievement_pct
    norm: {type: ratio, reference: 100, cap: 1.0}
  exp_departments:
    label: "Einsatz in verschiedenen Bereichen"
    cluster: erfahrung
    dimension: change_management
    source: n_departments
    norm: {type: ratio, reference: 3, cap: 1.0}
  exp_foreign:
    label: "Auslandsaufenthalt"
    cluster: erfahrung
    dimension: change_management
    source: foreign_assignment
    norm: {type: map, map: {0: 0.0, 1: 1.0}}
  hf_experience:
    label: "Berufserfahrung"
    cluster: erfahrung
    dimension: null             # zählt nicht zum Score
    source: experience_years
    norm: {type: ratio, reference: 20, cap: 1.0}   # eigene Setzung, nur Anzeige
  ss_social:
    label: "Soziale Kompetenz"
    cluster: persoenlichkeit
    dimension: communication
    source: manual              # Einschätzung durch den Coach, Skala 1–5
    norm: {type: linear, min: 1, max: 5}
```

Berufserfahrung zählt nicht zum Score, weil sie mit dem Alter zusammenhängt und Führungserfahrung nicht misst. Kriterien mit `source: manual` werden im Upload als `rating_leadership_<kriterium>` bzw. `rating_communication_<kriterium>` oder in der UI erfasst. Bei einer Einschätzung für `change_management`, `development` oder `feedback` (z. B. `hf_digital`, `mf_agility`) gilt: Sie wird im Themengebiet angezeigt, zählt aber nicht in den Score, solange die Betreuerin die Verrechnung nicht bestätigt.
