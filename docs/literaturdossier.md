> Literaturdossier (Kontextkopie). Kopie des Literaturdossiers für Claude Code, Grundlage für Kapitel 2. Seitenzahlen fehlen und müssen vor der Abgabe am Original ergänzt werden (`{{SEITE}}`).

# Theoretischer Bezugsrahmen – Literaturdossier

Arbeitsgrundlage für Kapitel 2 der Masterarbeit „Entwicklung eines KI-gestützten Tools zur Kompetenzanalyse und gezielten Förderung künftiger Führungskräfte“. Das Dossier ergänzt das Exposé und ist nicht zur Einreichung bestimmt. Stand: 23.11.2026. Seitenangaben für indirekte Zitate sind gemäß den Richtlinien der Professur beim Ausformulieren anhand der Originalquellen zu ergänzen.

# Suchstrategie der systematischen Literaturrecherche

Die Recherche folgt den Empfehlungen von vom Brocke et al. (2015) zur Dokumentation des Suchprozesses und der konzeptzentrierten Synthese nach Webster und Watson (2002). Tabelle 1 fasst das vorgeschlagene Protokoll zusammen.

| **Element** | **Festlegung** |
|:---|:---|
| Datenbanken | AIS eLibrary (Basket of Eight, ICIS, ECIS, WI), IEEE Xplore, ACM Digital Library, Scopus, Web of Science, PsycINFO (für Führungs- und Eignungsdiagnostik) |
| Suchblock A (Technologie) | "artificial intelligence" OR "machine learning" OR "algorithm*" OR "people analytics" OR "HR analytics" OR "large language model*" |
| Suchblock B (Anwendung) | "human resource\*" OR "talent management" OR "personnel selection" OR "promotion" OR "succession planning" |
| Suchblock C (Führung) | "leader*" OR "leadership potential" OR "high potential*" OR "leadership development" OR "competenc\*" |
| Verknüpfung | A AND B AND C; ergänzend A AND B AND ("fairness" OR "bias" OR "explainab*" OR "transparen*") |
| Zeitraum, Sprache | 2010 bis 2026; Englisch und Deutsch |
| Einschluss | Peer-reviewte Zeitschriften- und Konferenzbeiträge; Bezug zu KI-gestützter Bewertung, Auswahl oder Entwicklung von (Führungs-)Personal |
| Ausschluss | Reine Praxisbeiträge ohne Begutachtung (nur als Grey Literature kennzeichnen), Arbeiten ohne HR-Bezug |
| Ergänzung | Rückwärts- und Vorwärtssuche ausgehend von Schlüsselquellen (z. B. Tambe et al., 2019; Pan & Froese, 2023) |
| Synthese | Konzeptmatrix entlang der Dimensionen Anwendungsfeld, Datengrundlage, Verfahren, Evaluationsart, adressierte Grenzen |

Tabelle 1: Protokoll der Literaturrecherche (Vorschlag)

# Führungskompetenz, Führungspotenzial und Führungskräfteentwicklung

## Potenzial und seine Abgrenzung von Leistung

Silzer und Church (2009) unterscheiden grundlegende, wachstumsbezogene und karrierebezogene Dimensionen von Potenzial und beantworten damit die Leitfrage „Potential for what?“; die Vermengung von Leistung und Potenzial benennen Dries und Pepermans (2012) ausdrücklich. Dries und Pepermans (2012) entwickeln ein Konsensmodell mit den Quadranten analytische Fähigkeiten, Lernagilität, Leistungsmotivation und emergente Führung. Für den Prototyp folgt daraus, dass Leistungsindikatoren wie Zielerreichung nicht unreflektiert als Potenzialindikatoren gewichtet werden dürfen.

## Prädiktoren von Führungserfolg

Meta-analytisch hängen die Big-Five-Dimensionen mit Führungsemergenz und -effektivität zusammen, mit Extraversion als stärkstem Korrelat und einer multiplen Korrelation von .48 (Judge et al., 2002). Hoffman et al. (2011) zeigen, dass sowohl distale, stabile Merkmale als auch proximale, entwickelbare Fertigkeiten mit Führungseffektivität zusammenhängen; Letztere sind für ein Entwicklungsinstrument besonders relevant. Situational Judgement Tests weisen eine moderate Kriteriumsvalidität und inkrementelle Validität gegenüber kognitiven Fähigkeiten und Persönlichkeit auf (McDaniel et al., 2007). Sackett et al. (2022) korrigieren die Validitätsschätzungen vieler Auswahlverfahren deutlich nach unten; strukturierte Interviews liegen an der Spitze. Diese Befunde begrenzen, welche Vorhersagegüte für ein Potenzialmodell überhaupt plausibel ist.

## Führungskräfteentwicklung und Wirksamkeit

Day et al. (2014) beschreiben Führungskräfteentwicklung als längsschnittlichen, mehrebenigen Prozess und unterscheiden Leader Development (individuell) von Leadership Development (kollektiv). Lacerenza et al. (2017) belegen in einer Meta-Analyse die Wirksamkeit von Führungstrainings auf den Kriterienebenen Reaktion, Lernen, Transfer und Ergebnisse; wirksamkeitsfördernd sind eine Bedarfsanalyse, Feedback, mehrere Vermittlungsformen, verteilte Sitzungen und Präsenzanteile. Die Selbstbestimmungstheorie (Deci & Ryan, 2000) begründet die Lehrstuhlanforderung, Autonomie, Kompetenzerleben und soziale Eingebundenheit zu fördern. Psychologische Sicherheit (Edmondson, 1999) liefert eine validierte Teamskala für das moderne Führungsfeld „Psychologische Sicherheit“.

# Künstliche Intelligenz in der Personalanalyse

## Begriffe und Forschungsstand

Marler und Boudreau (2017) definieren HR Analytics als IT-gestützte HR-Praxis, die Analysen von HR-, Humankapital- und Leistungsdaten nutzt, um Geschäftswirkung nachzuweisen und datenbasierte Entscheidungen zu ermöglichen (S. 15), und stellen eine schmale peer-reviewte Evidenzbasis fest. Cheng und Hackett (2021) grenzen algorithmisches HRM begrifflich ab und kritisieren eine Lücke zwischen Forschung und Praxis. Pan und Froese (2023) analysieren 184 Artikel und konstatieren ein interdisziplinär fragmentiertes Feld mit schwacher theoretischer Fundierung. Tambe et al. (2019) führen die Kluft zwischen Versprechen und Realität auf vier Herausforderungen zurück: komplexe HR-Phänomene, kleine Datensätze, Fairness- und Rechtsanforderungen sowie Reaktionen der Beschäftigten. Ekuma (2024) überträgt die Diskussion auf die Personalentwicklung.

## Verfahren für den Prototyp

**– Textrepräsentation:** Transformer-Modelle (Devlin et al., 2019) und Satz-Embeddings (Reimers & Gurevych, 2019); parametereffizientes Fine-Tuning über LoRA (Hu et al., 2022) ist optional und sollte nur bei klarem Mehrwert gegenüber eingefrorenen Embeddings eingesetzt werden.

**– Tabellarische Merkmale:** Baumbasierte Ensembles wie XGBoost (Chen & Guestrin, 2016) übertreffen auf typischen Tabellendaten oft tiefe Netze (Grinsztajn et al., 2022); eine logistische Regression dient als interpretierbare Baseline (Rudin, 2019).

**– Synthetische Daten:** CTGAN (Xu et al., 2019) und GReaT (Borisov et al., 2023) für Tabellendaten; Train-Synthetic-Test-Real als Nutzenmaß (Esteban et al., 2017); Überblick bei Jordon et al. (2022).

**– Erklärbarkeit:** SHAP (Lundberg & Lee, 2017) und LIME (Ribeiro et al., 2016) als Post-hoc-Verfahren.

Empirische Validierungsstudien zeigen die Grenzen automatisierter Einschätzungen: Hickman et al. (2022) finden für videobasierte Persönlichkeitsschätzungen Validitätsbelege nur bei Training auf Fremdurteilen (mit gemischter Reliabilität), bei Training auf Selbstauskünften dagegen kaum Reliabilität oder Validität.

# Grenzen der KI-gestützten Personal- und Führungskräfteanalyse

## Messtheoretische Grenzen und Kriterienproblem

Aus Lebensläufen, Zeugnissen oder Selbstauskünften abgeleitete Merkmale sind Proxies. Ohne Reliabilitäts- und Validitätsnachweise im Sinne der DIN 33430 dürfen sie nicht als Kompetenzmessung interpretiert werden. Arbeitszeugnisse sind nach § 109 GewO wohlwollend zu formulieren, was die Varianz komprimiert. Zentral ist das Kriterienproblem: Für „Führungspotenzial“ existiert keine beobachtbare Ground Truth; spätere Beförderungen oder Leistungsurteile sind ihrerseits verzerrt und konfundieren Leistung mit Potenzial (Silzer & Church, 2009).

## Datenbezogene Grenzen und synthetische Daten

HR-Datensätze sind klein und heterogen (Tambe et al., 2019). Synthetische Daten mildern Zugangsprobleme, garantieren aber keinen Datenschutz und können Muster der Ursprungsdaten offenlegen (Stadler et al., 2022). Ein nicht signifikanter Kolmogorov-Smirnov-Test belegt keine Gleichheit der Verteilungen; hierfür sind Äquivalenztests und Effektmaße angezeigt (Lakens, 2017). Train-Synthetic-Test-Real setzt reale Testdaten voraus, die nicht zum Training des Generators verwendet wurden (Esteban et al., 2017). Werden Zielvariablen synthetisch erzeugt, lernt das Modell im Kern die Generierungsregeln; die Evaluation belegt dann Machbarkeit, nicht Validität.

## Bias und Fairness

Algorithmen können Diskriminierung über historische Daten, Proxy-Merkmale und Zielvariablendefinitionen reproduzieren (Barocas & Selbst, 2016; Mehrabi et al., 2021). Köchling und Wehner (2020) zeigen dies für Recruiting und Personalentwicklung anhand von 36 Studien. Wilson und Caliskan (2024) belegen für Embedding-basiertes Lebenslauf-Screening eine Bevorzugung weiß konnotierter Namen in 85,1 % der Vergleiche. Da Fairnesskriterien wie Kalibrierung und Fehlerratenbalance im Allgemeinen nicht gleichzeitig erfüllbar sind (Kleinberg et al., 2017), muss das gewählte Kriterium begründet werden (Hardt et al., 2016). Counterfactual Data Augmentation (Kaushik et al., 2020) ist ein Prüf- und Minderungsverfahren, kein Fairnessnachweis. Anbieterangaben zur Entzerrung sind häufig wenig transparent (Raghavan et al., 2020).

## Transparenz, Erklärbarkeit und Mensch-KI-Interaktion

Langer und König (2023) unterscheiden Opazität aus Sicht verschiedener Stakeholder und Strategien zu ihrer Reduktion. Rudin (2019) argumentiert, bei Entscheidungen mit hoher Tragweite interpretierbare Modelle statt nachträglich erklärter Black Boxes einzusetzen. Beschäftigte nehmen algorithmische HR-Entscheidungen als weniger fair wahr, weil sie Personen auf Kennzahlen reduzieren (Newman et al., 2020); Nutzende meiden Algorithmen, nachdem sie Fehler beobachtet haben (Dietvorst et al., 2015). Zugleich kann KI-Beratung einzigartiges menschliches Wissen verdrängen (Fügener et al., 2021) und die Balance zwischen persönlicher Integrität und Compliance zugunsten der Compliance verschieben (Leicht-Deobald et al., 2019). Giermindl et al. (2022) und Hunkenschroer und Luetge (2022) systematisieren die ethischen Risiken für Organisationen und Beschäftigte.

## Rechtlicher Rahmen

**– KI-Verordnung:** Emotionserkennung am Arbeitsplatz ist seit dem 2. Februar 2025 verboten (Art. 5 Abs. 1 lit. f); das Verbot betrifft Inferenzen aus biometrischen Daten, nicht standardisierte EQ-Fragebögen oder Fähigkeitstests (Bundesnetzagentur, o. J.). Systeme nach Anhang III Nr. 4 (Auswahl, Beförderung, Leistungsbewertung) sind Hochrisiko-Systeme; ihre Pflichten gelten nach Verordnung (EU) 2026/1744 ab dem 2. Dezember 2027. Relevant sind insbesondere menschliche Aufsicht (Art. 14), Betreiberpflichten einschließlich Information der Arbeitnehmervertretung (Art. 26) sowie die seit 27. Juli 2026 neu gefasste Pflicht zur Förderung von KI-Kompetenz (Art. 4).

**– DSGVO:** Nach EuGH (2023, C-634/21) kann ein Score selbst eine Entscheidung im Sinne von Art. 22 sein, wenn er maßgeblich ist; Art. 35 verlangt eine Datenschutz-Folgenabschätzung. Nach EuGH (2023, C-34/21) tragen nationale Beschäftigtendatenschutzregeln nur, wenn sie den Anforderungen von Art. 88 genügen.

**– BetrVG:** Mitbestimmung bei technischen Einrichtungen zur Verhaltens- und Leistungsüberwachung (§ 87 Abs. 1 Nr. 6), Personalfragebögen und Beurteilungsgrundsätzen (§ 94) sowie Auswahlrichtlinien (§ 95).

# Abbildung der Lehrstuhlanforderungen auf Literatur und Gestaltung

| **Anforderung (Vorgabe)** | **Fundierung** | **Gestaltungskonsequenz** |
|:---|:---|:---|
| Datensicherheit, Rollen, Logging, Löschkonzept | DSGVO Art. 5, 25, 32, 35 | Rollen- und Rechtekonzept, Audit-Log, Pseudonymisierung, Löschfristen |
| Qualität der KI | Sackett et al. (2022); Hickman et al. (2022) | Validierungsprotokoll, realistische Gütegrenzen, Baseline-Vergleich |
| Transparenz und menschliche Aufsicht | Art. 14 KI-VO; Langer & König (2023); Rudin (2019) | Erklärung je Score, Override mit Begründungspflicht, keine Auto-Entscheidung |
| Fairness | Köchling & Wehner (2020); Hardt et al. (2016) | Fairnessmetriken je Gruppe, Bias-Report im Dashboard |
| Keine Emotionserkennung | Art. 5 Abs. 1 lit. f KI-VO | Keine Video-, Audio- oder Biometrieanalyse; EQ nur über Testergebnisse |
| Mitbestimmung | §§ 87, 94, 95 BetrVG | Konfigurierbare Kriterien und Gewichte, dokumentierte Beurteilungsgrundsätze |
| Bedarfsanalyse, Rollenprofil | Lacerenza et al. (2017) | Soll-Profile je Rolle, Soll-Ist-Abgleich (Stufe 1) |
| Praxis und Feedback, Transfer | Lacerenza et al. (2017); Day et al. (2014) | Maßnahmenempfehlungen mit Formatmix und Transferaufgaben |
| Motivation, Wirkung auf vier Ebenen | Deci & Ryan (2000); Lacerenza et al. (2017) | Wahlmöglichkeiten bei Maßnahmen, Wirkungsmessung nach vier Kriterienebenen |

Tabelle 2: Anforderungen, Fundierung und Gestaltungskonsequenzen

# Kritische Prüfpunkte zu den Vorgaben

**– Zielgruppe:** Die Bewertung externer Kandidaten (Anhang III Nr. 4 lit. a KI-VO) und die Potenzialanalyse interner Beschäftigter (lit. b) unterscheiden sich in Datenlage und Rechtsgrundlage. Dimensionen wie Zielerreichung oder Mitarbeiterfeedback liegen nur für interne Personen vor.

**– Gewichtung 30/70:** In der Kriterienliste bezieht sich die Aufteilung von Hard Facts und Soft Skills auf den Anteil der Maßnahmen in den ersten Jahren, nicht zwingend auf Scoring-Gewichte.

**– Berechnungsbeispiel:** Die Gewichte der sechs Dimensionen summieren sich auf 100 %, die Beispielformel enthält jedoch nur fünf Dimensionen (ohne Zielerreichung, 15 %); die Bezeichnungen der Dimensionen weichen zudem zwischen Tabelle und Formel ab.

**– Synthetische Labels:** Werden Leistungs- und Potenzialwerte aus denselben Regeln erzeugt, die das Scoring nutzt, entsteht Zirkularität. Die Evaluation ist als Recovery-Test mit bekannter Datenstruktur zu rahmen.

**– Validierung:** Ein nicht signifikanter KS-Test (p \> 0,05) ist kein Gleichheitsnachweis; bei 30 bis 50 Seed-Profilen ist die Teststärke gering.

**– LLM-generierte Lebensläufe:** Sie übernehmen Stereotype der Sprachmodelle; die Bias-Prüfung muss deshalb bereits bei der Datenerzeugung ansetzen (Wilson & Caliskan, 2024).

**– Umfang:** Fine-Tuning mit LoRA/QLoRA, Hybridmodell, Dashboard und Expertenevaluation sind in 23 Wochen ambitioniert; eine Priorisierung (Muss/Kann) ist mit der Betreuerin abzustimmen.

# Literaturverzeichnis

Siehe `thesis/literatur.bib`.
