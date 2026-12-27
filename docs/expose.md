> Exposé (Kontextkopie). Kopie des Exposés für Claude Code, bei Bedarf lesen. Wo hier von Daten des Praxispartners die Rede ist, gilt der Stand aus `datenrestriktionen.md`: Es liegt noch kein Datensatz vor.

**Titel der Arbeit:** Entwicklung eines KI-gestützten Tools zur Kompetenz- und Potenzialanalyse interner Nachwuchsführungskräfte – Design und Evaluation einer erklärbaren Machine-Learning-Pipeline mit GAN-basierter Datenaugmentation

# Problemstellung und Motivation

Talent wird zunehmend als strategische Ressource verstanden; die meisten großen Organisationen haben daher formale Prozesse zur Identifikation und Beurteilung von Beschäftigten mit hohem Potenzial (High Potentials) etabliert (Silzer & Church, 2009). Es besteht jedoch wenig Einigkeit darüber, was Potenzial ausmacht (Silzer & Church, 2009), und aktuelle Leistung und künftiges Potenzial werden häufig vermengt (Dries & Pepermans, 2012). KI-gestützte People Analytics verspricht hier eine konsistentere, datenbasierte Entscheidungsunterstützung (Marler & Boudreau, 2017). Zugleich benennt die Forschung erhebliche Grenzen: schwer messbare Konstrukte, kleine Datenbestände, Verzerrungen sowie die mangelnde Nachvollziehbarkeit algorithmischer Urteile (Tambe et al., 2019; Köchling & Wehner, 2020; Giermindl et al., 2022).

Im betrachteten Anwendungsfall, der Personalentwicklung eines Automobilherstellers als Praxispartner, soll ein Tool bereits beschäftigte Mitarbeitende hinsichtlich ihres Führungspotenzials bewerten. Hierfür stellt der Praxispartner pseudonymisierte reale Personaldaten bereit. Personaldatensätze sind im Vergleich zu anderen KI-Anwendungsfeldern klein (Tambe et al., 2019) und hinsichtlich der Zielklasse voraussichtlich unausgewogen: Unternehmen stufen nach einer Umfrage typischerweise nur 5 bis 20 % der Beschäftigten als High Potentials ein, am häufigsten 10 % (Silzer & Church, 2009), und in einer Panelstudie mit 1.454 Beschäftigten japanischer Unternehmen wechselten jährlich durchschnittlich 3,0 % in eine Führungsposition (Kashima & Takahashi, 2025). Wie hoch dieser Anteil beim Praxispartner ist und ob die Daten zudem unvollständig oder uneinheitlich kodiert sind, wird in der explorativen Datenanalyse ermittelt. Daraus ergibt sich der technische Kern der Arbeit: eine reproduzierbare Machine-Learning-Pipeline von der Datenvorverarbeitung über Feature Engineering, Modellvergleich und Hyperparameteroptimierung bis zur Evaluation und Erklärung mittels SHAP sowie die Prüfung, ob mit einem Generative Adversarial Network (GAN) erzeugte synthetische Daten die Modellgüte bei kleinen Stichproben verbessern. Regulatorisch fällt ein solches System unter Anhang III Nr. 4 lit. b Verordnung (EU) 2024/1689 (Entscheidungen über Beförderungen sowie Leistungs- und Verhaltensbewertung in Beschäftigungsverhältnissen); die Hochrisiko-Pflichten greifen nach der Änderungsverordnung (EU) 2026/1744 ab dem 2. Dezember 2027. Die Verarbeitung von Beschäftigtendaten erfordert eine tragfähige Rechtsgrundlage nach Art. 6 und Art. 88 DSGVO (vgl. EuGH, 2023b), eine Datenschutz-Folgenabschätzung (Art. 35 DSGVO) sowie die Beteiligung des Betriebsrats (§ 87 Abs. 1 Nr. 6, § 94 BetrVG).

Eine erste Sichtung der Literatur deutet auf eine Gestaltungslücke hin: Technisch orientierte Arbeiten entwickeln KI-Werkzeuge für einzelne HR-Funktionen, managementorientierte Arbeiten untersuchen vorrangig deren Folgen, während eine theoriegeleitete Integration beider Perspektiven selten ist (Cheng & Hackett, 2021; Pan & Froese, 2023). Es fehlen insbesondere Artefakte, die ein praxisnahes Führungskompetenzmodell operationalisieren, einen transparenten regelbasierten Abgleich mit einer systematisch verglichenen, erklärbaren ML-Prognose auf realen Unternehmensdaten verbinden und rechtliche Anforderungen bereits im Entwurf verankern. Ob und in welchem Umfang diese Lücke besteht, wird im Rahmen der systematischen Literaturrecherche geprüft.

# Theoretischer Bezugsrahmen und Forschungsstand

Die Arbeit stützt sich auf vier Theoriestränge, die in der systematischen Literaturrecherche vertieft werden. Fachbegriffe und Abkürzungen sind in Abschnitt 7 (Glossar) allgemeinverständlich erläutert.

**Führungskompetenz, Führungspotenzial und Führungskräfteentwicklung.** Für den Potenzialbegriff fehlt eine einheitliche Definition; Silzer und Church (2009) beantworten die Leitfrage „Potential for what?“ mit einem integrierten Modell aus grundlegenden (foundational), wachstumsbezogenen (growth) und karrierebezogenen (career) Dimensionen. Dries und Pepermans (2012) betonen die notwendige Abgrenzung von aktueller Leistung und identifizieren analytische Fähigkeiten, Lernagilität, Leistungsmotivation und emergente Führung als Kerndimensionen. Meta-analytisch erklären die Big-Five-Dimensionen einen substanziellen Varianzanteil der Führungsemergenz und -effektivität (multiples R = .48; Judge et al., 2002); die prognostische Validität gängiger Auswahlverfahren ist jedoch geringer als lange angenommen (Sackett et al., 2022). Führungskräftetrainings sind wirksam, insbesondere bei vorheriger Bedarfsanalyse, Feedback, mehreren Vermittlungsformen und zeitlich verteilten Sitzungen; ihre Wirkung wird auf den Ebenen Reaktion, Lernen, Transfer und Ergebnisse gemessen (Lacerenza et al., 2017). Diese Befunde fundieren die inhaltlichen Vorgaben des Prototyps (Bedarfsanalyse, Praxis und Feedback, Transfer, Wirkung auf vier Ebenen); die Motivationsanforderung lässt sich über die Selbstbestimmungstheorie (Deci & Ryan, 2000), moderne Führungsfelder etwa über psychologische Sicherheit (Edmondson, 1999) theoretisch verankern.

**KI in der Personalanalyse.** HR Analytics (synonym People Analytics) ist eine IT-gestützte HR-Praxis, die deskriptive, visuelle und statistische Analysen von Daten zu HR-Prozessen, Humankapital und Organisationsleistung nutzt, um Geschäftswirkung nachzuweisen und datenbasierte Entscheidungen zu ermöglichen (Marler & Boudreau, 2017, S. 15). Übersichtsarbeiten zeigen ein interdisziplinär fragmentiertes Feld mit überwiegend schwacher Theorieentwicklung (Pan & Froese, 2023) sowie eine Kluft zwischen Versprechen und Realität, die auf komplexe HR-Phänomene, kleine Datensätze, Fairness- und Rechtsanforderungen sowie Reaktionen der Beschäftigten zurückgeführt wird (Tambe et al., 2019). Die empirische Evidenz für automatisierte Persönlichkeitseinschätzungen ist gemischt: Bei Hickman et al. (2022) zeigen videobasierte Persönlichkeitsschätzungen nur dann Validitätsbelege, wenn sie auf Fremdurteilen trainiert wurden; auf Selbstauskünften trainierte Modelle zeigen kaum Reliabilität oder Validität.

**Machine Learning für tabellarische Personaldaten.** Für den technischen Kern sind fünf Methodenfelder maßgeblich. (1) *Vorverarbeitung:* Die Behandlung fehlender Werte setzt eine Annahme über den Fehlmechanismus voraus (MCAR, MAR, MNAR; Rubin, 1976); als Imputationsverfahren stehen u. a. Multiple Imputation by Chained Equations (van Buuren & Groothuis-Oudshoorn, 2011) und das Random-Forest-basierte MissForest für gemischte Datentypen (Stekhoven & Bühlmann, 2012) zur Verfügung. Alle datenabhängigen Schritte sind innerhalb der Trainingsdaten anzupassen, um Data Leakage zu vermeiden (Kaufman et al., 2012). (2) *Feature Encoding und Klassenungleichgewicht:* Für hochkardinale kategoriale Merkmale erweist sich regularisiertes Target Encoding in einem großen Benchmark als überlegen (Pargent et al., 2022); unausgewogene Klassen lassen sich durch Gewichtung oder Oversampling wie SMOTE adressieren (Chawla et al., 2002). (3) *Modelle:* Auf typischen Tabellendaten übertreffen baumbasierte Modelle weiterhin Deep-Learning-Verfahren (Grinsztajn et al., 2022). Verglichen werden daher Random Forests (Breiman, 2001) und die Gradient-Boosting-Implementierungen XGBoost (Chen & Guestrin, 2016), LightGBM (Ke et al., 2017) und CatBoost, das eine durch Target Leakage verursachte Prediction Shift adressiert (Prokhorenkova et al., 2018), mit interpretierbaren Referenzmodellen. (4) *Hyperparameteroptimierung und Evaluation:* Zufallssuche ist effizienter als Grid Search (Bergstra & Bengio, 2012); Optuna stellt sequenzielle Suchstrategien und Pruning bereit (Akiba et al., 2019). Wird die Modellauswahl auf denselben Daten wie die Leistungsschätzung vorgenommen, entsteht eine optimistische Verzerrung, die eine verschachtelte Kreuzvalidierung erfordert (Varma & Simon, 2006; Cawley & Talbot, 2010). Neben ROC-Kurve und AUROC (Fawcett, 2006) ist bei unausgewogenen Klassen die Precision-Recall-Kurve aussagekräftiger (Saito & Rehmsmeier, 2015); da Boosting-Modelle verzerrte Wahrscheinlichkeiten liefern können, ist die Kalibrierung zu prüfen (Niculescu-Mizil & Caruana, 2005), und AUROC-Unterschiede sind mit dem Test nach DeLong et al. (1988) zu prüfen. (5) *Erklärbarkeit und synthetische Daten:* SHAP liefert additive Merkmalsbeiträge für einzelne Vorhersagen (Lundberg & Lee, 2017); TreeSHAP berechnet diese für Baummodelle exakt in polynomialer Zeit und aggregiert lokale zu globalen Erklärungen (Lundberg et al., 2020). GANs trainieren einen Generator und einen Diskriminator gegeneinander (Goodfellow et al., 2014); CTGAN adaptiert dieses Prinzip für gemischte Tabellendaten (Xu et al., 2019). Als statistische Vergleichsbasis dient das Synthetic Data Vault (Patki et al., 2016); die Nützlichkeit synthetischer Daten wird über das Train-Synthetic-Test-Real-Prinzip gemessen (Esteban et al., 2017, Preprint).

**Grenzen der KI-gestützten Personal- und Führungskräfteanalyse.** Erstens bestehen messtheoretische Grenzen: Aus Personaldaten abgeleitete Merkmale und Labels sind Proxies, keine validierten Konstruktmessungen im Sinne der DIN 33430. Zweitens reproduzieren Algorithmen historische Verzerrungen; in einer Studie zu sprachmodellbasiertem Lebenslauf-Screening wurden Namen mit weißer Konnotation in 85,1 % der Vergleiche bevorzugt (Wilson & Caliskan, 2024; vgl. Köchling & Wehner, 2020). Werden frühere Potenzialeinstufungen als Label genutzt, lernt das Modell genau diese menschlichen Urteile mit. Drittens sind Erklärungen begrenzt: Opazität, also die mangelnde Nachvollziehbarkeit, wie ein System zu seinem Ergebnis kommt, betrifft Stakeholder unterschiedlich (Langer & König, 2023), Shapley-Werte werfen mathematische Probleme auf und entsprechen nicht ohne Weiteres menschlichen Erklärungszielen (Kumar et al., 2020), und für Entscheidungen mit hoher Tragweite werden inhärent interpretierbare Modelle empfohlen (Rudin, 2019). Viertens schützen synthetische Daten nicht automatisch die Privatsphäre: Sie verhindern Inferenzangriffe entweder nicht oder verlieren an Nutzen (Stadler et al., 2022). Fünftens kann People Analytics menschliches Urteilsvermögen marginalisieren (Giermindl et al., 2022) und die Balance zwischen persönlicher Integrität und Compliance verschieben (Leicht-Deobald et al., 2019). Sechstens setzt das Recht enge Grenzen: Nach dem SCHUFA-Urteil kann bereits ein Score eine automatisierte Entscheidung im Sinne von Art. 22 DSGVO darstellen, wenn er für die Entscheidung maßgeblich ist (EuGH, 2023a); nationale Beschäftigtendatenschutzregeln sind nur anwendbar, soweit sie Art. 88 Abs. 2 DSGVO genügen (EuGH, 2023b).

# Forschungsfragen, Zielsetzung und Abgrenzung

Ziel der Arbeit ist die Konzeption, prototypische Implementierung und Evaluation eines KI-gestützten Entscheidungsunterstützungssystems, das interne Beschäftigte hinsichtlich ihres Führungspotenzials bewertet, die Bewertung erklärt und daraus gezielte Entwicklungsmaßnahmen ableitet. Daraus ergeben sich vier Forschungsfragen (FF):

**– FF1 (Anforderungen):** Welche technischen, rechtlichen und inhaltlichen Anforderungen sind an ein KI-gestütztes System zur Potenzialanalyse interner Beschäftigter zu stellen, und wie lassen sie sich in Gestaltungsprinzipien überführen?

**– FF2 (ML-Pipeline):** Welche Kombination aus Vorverarbeitung, Feature Encoding, Lernverfahren und Hyperparameteroptimierung erzielt auf den realen Daten des Praxispartners die beste Prognosegüte (AUROC, PR-AUC, Kalibrierung), und welchen Mehrwert bieten baumbasierte Ensembles gegenüber dem regelbasierten Kriterienscore und interpretierbaren Referenzmodellen?

**– FF3 (Synthetische Daten):** Inwieweit verbessert eine CTGAN-basierte Datenaugmentation die Prognosegüte gegenüber dem Training auf realen Daten und gegenüber SMOTE, und welche Datentreue und Privatsphärerisiken weisen die synthetischen Daten auf?

**– FF4 (Prototyp und Evaluation):** Wie lassen sich Prognose, lokale und globale SHAP-Erklärungen und der Soll-Ist-Abgleich in einen Prototyp integrieren, der die Vorgaben der Betreuung erfüllt, und wie beurteilen Fachleute dessen Nützlichkeit, Transparenz und Fairness?

Die Arbeit entwickelt kein psychometrisch validiertes Diagnostikinstrument. Die Scores dienen als Entscheidungsunterstützung; die Personalentscheidung verbleibt beim Menschen. Die Evaluation weist die interne prognostische Güte auf den Daten eines Unternehmens nach; kausale Aussagen und eine Übertragbarkeit auf andere Organisationen sind nicht beabsichtigt. Da die Zielvariable aus bisherigen Personalentscheidungen gebildet wird, misst die Prognosegüte die Übereinstimmung mit diesen Entscheidungen, nicht „wahres“ Führungspotenzial.

# Methodisches Vorgehen

Die Arbeit folgt dem Design-Science-Research-Paradigma (Hevner et al., 2004) und orientiert sich am Prozessmodell nach Peffers et al. (2007). Ein Artefakt ist in diesem Paradigma das vom Forschenden gestaltete Ergebnis. Hevner et al. (2004) unterscheiden vier Artefakttypen: Konstrukte (Begriffe und Symbole), Modelle (Abstraktionen und Darstellungen), Methoden (Algorithmen und Vorgehensweisen) und Instanziierungen (implementierte und prototypische Systeme). Hauptergebnis dieser Arbeit ist eine Instanziierung, also ein lauffähiger Software-Prototyp, der zeigt, dass das Konzept technisch umsetzbar ist und seinen Zweck erfüllt. Ergänzend entstehen ein Modell (die Systemarchitektur mit ML-Pipeline) und Gestaltungsprinzipien als übertragbares Gestaltungswissen. Der angestrebte Beitrag ist nach Gregor und Hevner (2013) eine Verbesserung (Improvement), also eine neue Lösung für ein bekanntes Problem. Innerhalb der Aktivität Entwurf und Entwicklung strukturiert CRISP-DM als De-facto-Standard für Data-Mining-Projekte die ML-Pipeline (Schröer et al., 2021). Tabelle 1 ordnet die Aktivitäten den Forschungsfragen zu.

| **DSRM-Aktivität** | **Umsetzung in der Arbeit** | **FF** |
|:---|:---|:---|
| Problemidentifikation | Systematische Literaturrecherche nach vom Brocke et al. (2015) und Webster und Watson (2002) in AISeL, IEEE Xplore, ACM Digital Library, Scopus und Web of Science; Konzeptmatrix | – |
| Zieldefinition | Anforderungen aus Literatur, Vorgaben der Betreuung (technisch, rechtlich, inhaltlich), Workshops mit dem Praxispartner und Regulatorik (KI-VO, DSGVO, BetrVG); Gestaltungsprinzipien | FF1 |
| Entwurf und Entwicklung | ML-Pipeline nach CRISP-DM (Tabelle 2) auf realen pseudonymisierten Daten; CTGAN-Augmentation; Prototyp mit Reifegradstufen eins bis drei (regelbasierter Soll-Ist-Abgleich, Matching-Score, Ranking) und Stufe vier (ML-Potenzialprognose mit SHAP und Lückenanalyse) | FF2, FF3 |
| Demonstration | Anwendung auf anonymisierte Fallbeispiele aus dem Datenbestand des Praxispartners | FF4 |
| Evaluation | Rahmen nach Venable et al. (2016): (a) künstlich-summativ: Modellvergleich auf zurückgehaltenen realen Testdaten, Fairness-Audit (Equal Opportunity; Hardt et al., 2016), Bewertung synthetischer Daten; (b) naturalistisch: Expertenevaluation mit fünf bis acht Fachleuten aus Personalentwicklung und HR-IT, Auswertung per qualitativer Inhaltsanalyse (Kuckartz & Rädiker, 2022) | FF2–FF4 |
| Kommunikation | Masterarbeit, Kolloquium, dokumentiertes Code-Repository mit Datasheet und Model Card (Gebru et al., 2021; Mitchell et al., 2019) | – |

Tabelle 1: Zuordnung der DSRM-Aktivitäten (in Anlehnung an Peffers et al., 2007)

**Datengrundlage.** Der Praxispartner stellt einen pseudonymisierten Export bereit, der voraussichtlich Stammdaten (z. B. Betriebszugehörigkeit, Funktionsebene, Bereich), Qualifikationen und Weiterbildungen, Zielerreichung und Leistungsbeurteilungen, Mitarbeiter- bzw. 360-Grad-Feedback sowie frühere Potenzialeinstufungen umfasst. Die Merkmale werden auf den vorgegebenen Kriterienkatalog (Hard Facts und Soft Skills) abgebildet; daraus resultiert ein Datenschema, das zugleich die Frage beantwortet, welche Daten für das Tool erforderlich sind. Die Zielvariable wird gemeinsam mit dem Praxispartner festgelegt (Arbeitsdefinition: Übernahme einer Führungsfunktion oder High-Potential-Einstufung innerhalb eines definierten Zeitfensters). Merkmale werden ausschließlich zu einem Zeitpunkt vor dem Label erhoben, um zeitliches Leakage auszuschließen. Datennutzungsvereinbarung, Datenschutz-Folgenabschätzung und Zustimmung des Betriebsrats sind Voraussetzung für Meilenstein M1. Tabelle 2 fasst die Pipeline zusammen.

| **Schritt** | **Geplantes Vorgehen** | **Bezug** |
|:---|:---|:---|
| Explorative Datenanalyse und Bereinigung | Profiling, Dubletten, Plausibilitätsregeln, Ausreißer (IQR und fachliche Regeln), Vereinheitlichung von Kodierungen; Analyse des Fehlmechanismus | Rubin (1976) |
| Imputation | Vergleich von Median/Modus, MICE und MissForest, jeweils mit Missing-Indikatoren; Anpassung nur auf Trainingsfolds innerhalb einer scikit-learn-Pipeline | van Buuren & Groothuis-Oudshoorn (2011); Stekhoven & Bühlmann (2012); Kaufman et al. (2012) |
| Feature Engineering und Encoding | Ordinale Kodierung geordneter Merkmale (z. B. Abschluss), One-Hot-Encoding nominaler Merkmale, regularisiertes Target Encoding hochkardinaler Merkmale, native Kategorienbehandlung in CatBoost und LightGBM, Skalierung für LR und MLP; optional Satz-Embeddings eines deutschsprachigen BERT-Modells aus Freitexten (Late Fusion) | Pargent et al. (2022); Devlin et al. (2019); Reimers & Gurevych (2019) |
| Klassen­ungleich­gewicht | Klassengewichte bzw. scale_pos_weight; SMOTE ausschließlich innerhalb der Trainingsfolds; Vergleich mit CTGAN-Augmentation (FF3) | Chawla et al. (2002) |
| Modellvergleich | Baselines: regelbasierter Kriterienscore (Gewichtung lt. Vorgabe), logistische Regression (L1/L2), Entscheidungsbaum; Ensembles: Random Forest, XGBoost, LightGBM, CatBoost; Vergleichsverfahren: MLP (PyTorch) | Breiman (2001); Chen & Guestrin (2016); Ke et al. (2017); Prokhorenkova et al. (2018); Grinsztajn et al. (2022) |
| Hyperparameter­optimierung | Optuna (TPE-Sampler) gegen Random Search bei gleichem Trial-Budget; verschachtelte stratifizierte Kreuzvalidierung (außen 5, innen 3 Folds); Experiment-Tracking mit MLflow | Bergstra & Bengio (2012); Akiba et al. (2019); Varma & Simon (2006); Cawley & Talbot (2010) |
| Evaluation | ROC-Kurven und AUROC, PR-Kurven und PR-AUC, Precision, Recall und F1 am gewählten Schwellenwert, Brier Score und Kalibrierungskurven; Bootstrap-Konfidenzintervalle, DeLong-Test für AUROC-Vergleiche | Fawcett (2006); Saito & Rehmsmeier (2015); Niculescu-Mizil & Caruana (2005); DeLong et al. (1988) |
| Erklärbarkeit | Global: mittlere \|SHAP\|-Werte, Beeswarm- und Dependence-Plots; lokal: Waterfall-Plot je Beschäftigtem als Grundlage der Lückenanalyse; Stabilität der Rangfolgen über Folds | Lundberg & Lee (2017); Lundberg et al. (2020); Kumar et al. (2020) |
| Synthetische Daten | CTGAN je äußerem Trainingsfold, Testdaten bleiben real; Vergleich mit Gaussian-Copula-Synthesizer (SDV), optional GReaT; Datentreue (KS-Statistik als Effektmaß, Korrelationsdifferenzen), Nutzen (TRTR, TSTR, Augmentation), Privatsphäre (Distance to Closest Record, Membership Inference) | Goodfellow et al. (2014); Xu et al. (2019); Patki et al. (2016); Borisov et al. (2023); Esteban et al. (2017); Stadler et al. (2022) |

Tabelle 2: Geplante ML-Pipeline

Die Gewichtung des regelbasierten Kriterienscores wird als multikriterielles Entscheidungsproblem modelliert und mittels Sensitivitätsanalysen auf Rangstabilität geprüft (vgl. Wieckowski et al., 2025). Erreicht ein interpretierbares Modell eine vergleichbare Güte wie die Ensembles, wird es im Sinne von Rudin (2019) bevorzugt; diese Entscheidungsregel wird vorab festgelegt.

**Prototyp.** Der Prototyp setzt die Vorgaben der Betreuung um: Backend mit FastAPI (Modell-Serving, Scoring), Frontend mit Streamlit; Suchprofile, Filter (Standort, Bereich, Level), Detailansicht je Person mit Soll-Ist-Abgleich, Matching-Score und Ampellogik (kritisch 0–59, neutral mit Auflagen 60–84, voll erfüllt 85–100), Ranking-Dashboard, Maßnahmenverwaltung mit Erinnerungen, Export (XLSX, PPT) sowie Datenimport aus HR-Systemen (im Prototyp per CSV, Schnittstellen zu SAP oder Workday als Konzept). Auf Stufe vier ergänzen Potenzialwahrscheinlichkeit, SHAP-Erklärung und daraus abgeleitete Entwicklungsempfehlungen die Ansicht; die Empfehlungen folgen den inhaltlichen Vorgaben (Bedarfsanalyse, Praxis und Feedback, Transfer, Motivation, Wirkung auf vier Ebenen). Compliance-Funktionen sind Teil des Entwurfs: Rollen- und Rechtekonzept, Protokollierung, Verschlüsselung, Hosting in der EU, Kennzeichnung KI-generierter Ausgaben und eine Übersteuerungsfunktion für Coach bzw. Führungskraft, sodass keine ausschließlich automatisierte Entscheidung entsteht.

# Geplante Gliederung der Masterarbeit

Der geplante Umfang beträgt rund 60 Seiten Textteil; die Seitenangaben sind Richtwerte.

| **Nr.** | **Kapitel** | **Seiten** |
|:---|:---|:---|
| **1** | **Einleitung** | **5** |
| 1.1 | Ausgangssituation und Problemstellung | 2 |
| 1.2 | Forschungsfragen und Zielsetzung | 1.5 |
| 1.3 | Forschungsmethodik (DSR, CRISP-DM) und Aufbau der Arbeit | 1.5 |
| **2** | **Theoretische Grundlagen und Forschungsstand** | **13** |
| 2.1 | Führungskompetenz, Führungspotenzial und Führungskräfteentwicklung | 3 |
| 2.2 | KI in der Personalanalyse: People Analytics und algorithmisches HRM | 2 |
| 2.3 | Machine Learning für tabellarische Daten | 5 |
| 2.3.1 | Datenvorverarbeitung, Imputation und Feature Encoding | 1 |
| 2.3.2 | Baumbasierte Ensembles und Vergleichsverfahren | 1 |
| 2.3.3 | Hyperparameteroptimierung und Evaluationsmetriken | 1 |
| 2.3.4 | Erklärbarkeit mit SHAP | 1 |
| 2.3.5 | Generative Modelle für synthetische Tabellendaten (GAN, CTGAN) | 1 |
| 2.4 | Grenzen der KI-gestützten Personal- und Führungskräfteanalyse | 2 |
| 2.5 | Systematische Literaturrecherche und Forschungslücke | 1 |
| **3** | **Anforderungsanalyse** | **5** |
| 3.1 | Technische Anforderungen | 2 |
| 3.2 | Rechtliche und ethische Anforderungen | 2 |
| 3.3 | Inhaltliche Anforderungen und Gestaltungsprinzipien | 1 |
| **4** | **Datengrundlage und ML-Pipeline** | **14** |
| 4.1 | Datenquellen, Datenschutz und Definition der Zielvariable | 2 |
| 4.2 | Explorative Datenanalyse und Datenqualität | 2 |
| 4.3 | Datenbereinigung und Imputation | 2 |
| 4.4 | Feature Engineering und Encoding | 2 |
| 4.5 | Synthetische Datenerzeugung mit CTGAN | 2 |
| 4.6 | Modelltraining, Hyperparameteroptimierung und Experimentdesign | 4 |
| **5** | **Konzeption und Implementierung des Prototyps** | **9** |
| 5.1 | Systemarchitektur und Reifegradmodell | 2 |
| 5.2 | Regelbasierter Soll-Ist-Abgleich, Matching-Score und Ranking | 2 |
| 5.3 | Integration der Potenzialprognose und SHAP-Erklärungen | 2 |
| 5.4 | Entwicklungsempfehlungen und Maßnahmenverwaltung | 1.5 |
| 5.5 | Benutzeroberfläche und Compliance-Funktionen | 1.5 |
| **6** | **Evaluation** | **8** |
| 6.1 | Modellvergleich: ROC/AUROC, PR-AUC, Kalibrierung | 2.5 |
| 6.2 | Globale und lokale Erklärbarkeit | 1.5 |
| 6.3 | Fairness-Audit | 1 |
| 6.4 | Effekt synthetischer Daten: Treue, Nutzen, Privatsphäre | 1.5 |
| 6.5 | Expertenevaluation des Prototyps | 1.5 |
| **7** | **Diskussion und Limitationen** | **4** |
| 7.1 | Diskussion der Ergebnisse und Gestaltungsprinzipien | 2.5 |
| 7.2 | Limitationen | 1.5 |
| **8** | **Fazit und Ausblick** | **2** |
|  | **Summe Textteil** | **60** |

Zusätzlich: Abkürzungs-, Abbildungs- und Tabellenverzeichnis, Literaturverzeichnis, Anhang (u. a. Anforderungskatalog, Datenschema, Hyperparameterräume, vollständige Ergebnistabellen, Interviewleitfaden) sowie Ehrenwörtliche Erklärung einschließlich Erklärung zur Nutzung generativer KI.

# Zeitplanung

Die Zeitplanung basiert auf einer Bearbeitungszeit von 23 Wochen und sieht fünf Meilensteine (M) vor.

| **Woche** | **Arbeitspaket** | **Ergebnis** |
|:---|:---|:---|
| 1–3 | Systematische Literaturrecherche, theoretische Grundlagen | Konzeptmatrix, Kapitel 2 (Entwurf) |
| 3–5 | Anforderungsanalyse; Datennutzungsvereinbarung, DSFA und Abstimmung mit dem Betriebsrat; Festlegung der Zielvariable | M1: Anforderungskatalog, Datenschema, Datenzugang |
| 5–7 | Explorative Datenanalyse, Bereinigung, Imputation, Encoding | M2: reproduzierbare Vorverarbeitungspipeline |
| 7–10 | Modelltraining, Hyperparameteroptimierung, Modellvergleich, SHAP | M3: Ergebnisse Modellvergleich |
| 9–11 | CTGAN-Training und Bewertung der synthetischen Daten | Ergebnisse FF3 |
| 10–14 | Implementierung des Prototyps und Integration des Modells | M4: lauffähiger Prototyp |
| 14–16 | Fairness-Audit und Expertenevaluation | M5: Evaluationsergebnisse |
| 16–20 | Niederschrift Kapitel 3 bis 8 | Vollständige Rohfassung |
| 20–22 | Überarbeitung, Korrekturlesen, Formatierung | Endfassung |
| 23 | Puffer und Abgabe | Abgabe der Masterarbeit |

Tabelle 3: Zeitplan der Masterarbeit

# Glossar der Fachbegriffe und Abkürzungen

Das Glossar erläutert die im Exposé verwendeten Fachbegriffe und Abkürzungen so, dass sie auch ohne technischen Hintergrund verständlich sind. Die Erläuterungen sind eigene Zusammenfassungen in Anlehnung an die im Text zitierten Quellen; sie ersetzen nicht die dortigen Definitionen.

| **Begriff / Abkürzung** | **Erläuterung** |
|---|---|
| **Forschungsmethodik** |  |
| **Artefakt** | Das im Rahmen der Forschung gestaltete Ergebnis. Nach Hevner et al. (2004) kann es ein Konstrukt (Begriffe), ein Modell (vereinfachte Darstellung), eine Methode (Vorgehensweise, Algorithmus) oder eine Instanziierung sein. |
| **Instanziierung** | Artefakttyp: ein tatsächlich programmiertes, lauffähiges System (hier der Software-Prototyp). Sie belegt, dass ein Konzept praktisch umsetzbar ist. |
| **Design Science Research (DSR)** | Forschungsansatz der Wirtschaftsinformatik, bei dem ein Artefakt zur Lösung eines praktischen Problems entwickelt und anschließend wissenschaftlich bewertet wird. |
| **DSRM** | Design Science Research Methodology; Prozessmodell nach Peffers et al. (2007) mit sechs Schritten von der Problemidentifikation bis zur Kommunikation. |
| **Gestaltungsprinzip** | Übertragbare Handlungsregel für die Gestaltung ähnlicher Systeme (z. B. „Erklärungen müssen für jede einzelne Bewertung abrufbar sein“). |
| **Improvement (Verbesserung)** | Beitragstyp nach Gregor und Hevner (2013): neue Lösung für ein bereits bekanntes Problem. |
| **CRISP-DM** | Cross-Industry Standard Process for Data Mining; Standardvorgehen für Datenanalyseprojekte von Geschäftsverständnis über Datenaufbereitung und Modellierung bis zum Einsatz. |
| **Systematische Literaturrecherche (SLR)** | Nachvollziehbar dokumentierte Suche und Auswertung von Fachliteratur nach festgelegten Suchbegriffen, Datenbanken und Auswahlkriterien. |
| **Konzeptmatrix** | Tabelle, die Quellen den behandelten Konzepten zuordnet und so Forschungslücken sichtbar macht (Webster & Watson, 2002). |
| **Künstlich-summative und naturalistische Evaluation** | Evaluationsarten nach Venable et al. (2016): künstlich = unter kontrollierten Bedingungen (z. B. Testdaten), naturalistisch = mit realen Nutzenden im realen Umfeld; summativ = abschließende Bewertung. |
| **Qualitative Inhaltsanalyse** | Regelgeleitete Auswertung von Texten (hier Interviewtranskripten) anhand eines Kategoriensystems. |
| **Grey Literature, Preprint** | Nicht begutachtete Veröffentlichungen (z. B. Berichte, Vorabfassungen auf arXiv); werden nur mit Kennzeichnung verwendet. |
| **FF, M** | Forschungsfrage, Meilenstein. |
| **Personal und Organisation** |  |
| **People Analytics (HR Analytics)** | IT-gestützte Auswertung von Personaldaten, um personalbezogene Entscheidungen datenbasiert zu treffen (Marler & Boudreau, 2017). |
| **Algorithmisches HRM** | Einsatz von Algorithmen zur Unterstützung oder Automatisierung von Entscheidungen im Personalmanagement (HRM = Human Resource Management). |
| **High Potential, Talent Review** | Beschäftigte, denen ein hohes Entwicklungspotenzial zugeschrieben wird; Talent Review = regelmäßige Runde, in der Führungskräfte dieses Potenzial einschätzen. |
| **360-Grad-Feedback** | Rückmeldung zu einer Person aus mehreren Perspektiven (Vorgesetzte, Kolleginnen und Kollegen, Mitarbeitende, Selbsteinschätzung). |
| **Big Five** | Fünf-Faktoren-Modell der Persönlichkeit: Offenheit, Gewissenhaftigkeit, Extraversion, Verträglichkeit, Neurotizismus. |
| **Meta-Analyse** | Statistische Zusammenfassung der Ergebnisse vieler Einzelstudien zu einer Gesamtaussage. |
| **Lernagilität** | Fähigkeit und Bereitschaft, aus Erfahrungen schnell zu lernen und das Gelernte in neuen Situationen anzuwenden. |
| **Konstrukt, Proxy** | Konstrukt = nicht direkt beobachtbare Eigenschaft (z. B. Führungspotenzial); Proxy = beobachtbarer Ersatzindikator, der das Konstrukt nur näherungsweise abbildet. |
| **Validität, Reliabilität** | Validität = misst ein Verfahren tatsächlich das, was es messen soll; Reliabilität = misst es zuverlässig und wiederholbar. |
| **DIN 33430** | Deutsche Norm mit Qualitätsanforderungen an berufsbezogene Eignungsdiagnostik. |
| **Selbstbestimmungstheorie** | Motivationstheorie (Deci & Ryan, 2000): Motivation entsteht v. a. durch Erleben von Autonomie, Kompetenz und sozialer Eingebundenheit. |
| **Psychologische Sicherheit** | Gemeinsame Überzeugung im Team, dass man Fehler und Bedenken ohne negative Folgen ansprechen kann (Edmondson, 1999). |
| **Recht und Regulierung** |  |
| **KI-VO** | Verordnung (EU) 2024/1689 über künstliche Intelligenz (AI Act). |
| **Hochrisiko-KI-System** | KI-System, das nach Anhang III KI-VO besonderen Pflichten unterliegt (u. a. Risikomanagement, Dokumentation, menschliche Aufsicht); umfasst KI für Beförderungs- und Leistungsentscheidungen. |
| **DSGVO** | Datenschutz-Grundverordnung, Verordnung (EU) 2016/679. |
| **DSFA** | Datenschutz-Folgenabschätzung nach Art. 35 DSGVO; Pflichtprüfung der Risiken bei Datenverarbeitungen mit hohem Risiko. |
| **BetrVG** | Betriebsverfassungsgesetz; regelt u. a. die Mitbestimmung des Betriebsrats bei technischen Systemen zur Leistungs- und Verhaltenskontrolle. |
| **EuGH** | Gerichtshof der Europäischen Union. |
| **Automatisierte Entscheidung (Art. 22 DSGVO)** | Entscheidung mit rechtlicher oder ähnlich erheblicher Wirkung, die ausschließlich von einem System ohne maßgebliche menschliche Prüfung getroffen wird. |
| **Pseudonymisierung** | Ersetzen direkter Identifikationsmerkmale (z. B. Name) durch Kennungen; die Zuordnung ist nur mit getrennt verwahrtem Zusatzwissen möglich. |
| **Daten und Vorverarbeitung** |  |
| **KI, ML** | Künstliche Intelligenz; Machine Learning (maschinelles Lernen) = Verfahren, die Muster aus Beispieldaten lernen, statt fest programmierten Regeln zu folgen. |
| **Feature (Merkmal)** | Eingangsgröße eines Modells, z. B. Betriebszugehörigkeit oder Weiterbildungsanzahl. |
| **Label, Zielvariable** | Das zu prognostizierende Ergebnis, z. B. „Übernahme einer Führungsfunktion: ja/nein“. |
| **Tabellarische Daten** | Daten in Zeilen (Personen) und Spalten (Merkmale), wie in einer Excel-Tabelle. |
| **EDA** | Explorative Datenanalyse; erste Sichtung der Daten mit Kennzahlen und Grafiken, um Struktur und Qualitätsprobleme zu erkennen. |
| **Datenbereinigung** | Entfernen bzw. Korrigieren von Dubletten, unplausiblen Werten und uneinheitlichen Schreibweisen. |
| **Ausreißer, IQR** | Ausreißer = ungewöhnlich extreme Werte; IQR (Interquartilsabstand) = Spannweite der mittleren 50 % der Werte, häufig zur Ausreißererkennung genutzt. |
| **Imputation** | Ersetzen fehlender Werte durch geschätzte Werte. |
| **MCAR, MAR, MNAR** | Fehlmechanismen nach Rubin (1976): Werte fehlen völlig zufällig (MCAR), zufällig in Abhängigkeit von beobachteten Merkmalen (MAR) oder in Abhängigkeit vom fehlenden Wert selbst (MNAR). |
| **MICE** | Multiple Imputation by Chained Equations; schätzt fehlende Werte schrittweise aus den übrigen Merkmalen. |
| **MissForest** | Imputationsverfahren, das fehlende Werte mit Random Forests schätzt; geeignet für gemischte Datentypen. |
| **Missing-Indikator** | Zusätzliches Ja/Nein-Merkmal, das anzeigt, ob ein Wert ursprünglich gefehlt hat. |
| **Data Leakage** | Unzulässiges Einfließen von Informationen in das Training, die im Einsatz nicht verfügbar wären (z. B. aus den Testdaten oder aus der Zukunft); führt zu geschönten Ergebnissen. |
| **Encoding** | Umwandlung von Kategorien (z. B. „Vertrieb“, „Produktion“) in Zahlen, damit Modelle sie verarbeiten können. |
| **One-Hot-, ordinales, Target Encoding** | One-Hot: eine Ja/Nein-Spalte je Kategorie; ordinal: Rangzahlen für geordnete Kategorien (z. B. Abschlüsse); Target Encoding: Ersetzen einer Kategorie durch den durchschnittlichen Zielwert dieser Kategorie, regularisiert gegen Überanpassung. |
| **Hochkardinal** | Merkmal mit sehr vielen verschiedenen Ausprägungen (z. B. Kostenstellen). |
| **Skalierung** | Umrechnung von Merkmalen auf vergleichbare Wertebereiche; nötig für Verfahren wie logistische Regression oder neuronale Netze. |
| **Klassenungleichgewicht** | Eine Ergebnisklasse ist deutlich seltener als die andere (z. B. wenige Beförderte, viele Nicht-Beförderte). |
| **SMOTE, Oversampling** | Oversampling = Vermehrung der seltenen Klasse im Training; SMOTE erzeugt dazu künstliche Fälle zwischen ähnlichen vorhandenen Fällen. |
| **Klassengewichte, scale_pos_weight** | Stärkere Gewichtung von Fehlern bei der seltenen Klasse im Training; scale_pos_weight ist der entsprechende Parameter in XGBoost. |
| **Late Fusion, Satz-Embedding, BERT** | Satz-Embedding = Zahlenvektor, der die Bedeutung eines Textes abbildet; BERT = vortrainiertes Sprachmodell zur Erzeugung solcher Vektoren; Late Fusion = getrennte Verarbeitung von Text- und Tabellendaten mit späterer Zusammenführung. |
| **Modelle und Training** |  |
| **Training, Testdaten** | Training = Lernen eines Modells aus Beispieldaten; Testdaten = zurückgehaltene Daten, die nur zur abschließenden Bewertung dienen. |
| **Baseline** | Einfaches Vergleichsmodell, an dem komplexere Modelle gemessen werden. |
| **Regelbasierter Kriterienscore** | Gewichtete Punktzahl nach fest vorgegebenen Kriterien und Gewichten, ohne maschinelles Lernen. |
| **Logistische Regression, L1/L2** | Statistisches Standardmodell für Ja/Nein-Prognosen; L1/L2 = Regularisierung, die zu große Gewichte bestraft und so Überanpassung reduziert. |
| **Entscheidungsbaum** | Modell aus aufeinanderfolgenden Wenn-dann-Regeln; leicht nachvollziehbar. |
| **Ensemble** | Kombination vieler Einzelmodelle zu einer gemeinsamen Prognose. |
| **Random Forest** | Ensemble vieler Entscheidungsbäume, die auf zufälligen Teilmengen der Daten und Merkmale trainiert werden (Breiman, 2001). |
| **Gradient Boosting** | Ensemble-Verfahren, bei dem jeder neue Baum die Fehler der bisherigen Bäume korrigiert. |
| **XGBoost, LightGBM, CatBoost** | Verbreitete Softwareimplementierungen des Gradient Boosting; CatBoost behandelt kategoriale Merkmale besonders und vermeidet dabei eine Verzerrung (Prediction Shift). |
| **MLP, PyTorch** | Multilayer Perceptron = einfaches künstliches neuronales Netz; PyTorch = Programmbibliothek zu dessen Entwicklung. |
| **Overfitting (Überanpassung)** | Ein Modell lernt die Trainingsdaten auswendig und schneidet bei neuen Daten schlechter ab. |
| **Hyperparameter** | Einstellungen eines Lernverfahrens, die vor dem Training festgelegt werden (z. B. Anzahl und Tiefe der Bäume). |
| **Hyperparameteroptimierung (HPO)** | Systematische Suche nach der besten Kombination von Hyperparametern. |
| **Grid Search, Random Search** | Grid Search probiert alle Kombinationen eines festen Rasters; Random Search zieht Kombinationen zufällig. |
| **Optuna, TPE, Trial, Pruning** | Optuna = Software für HPO; TPE (Tree-structured Parzen Estimator) = Suchstrategie, die aus bisherigen Versuchen lernt; Trial = ein Versuch mit einer Kombination; Pruning = vorzeitiger Abbruch wenig aussichtsreicher Versuche. |
| **Kreuzvalidierung, Fold, stratifiziert** | Die Daten werden in k Teile (Folds) geteilt; jedes Teil dient einmal als Testteil. Stratifiziert = jeder Fold enthält denselben Anteil der seltenen Klasse. |
| **Verschachtelte Kreuzvalidierung (nested CV)** | Innere Kreuzvalidierung zur Wahl der Hyperparameter, äußere zur unverzerrten Leistungsschätzung; verhindert zu optimistische Ergebnisse. |
| **MLflow** | Software zur Protokollierung von Experimenten (Parameter, Ergebnisse, Modelle), um Ergebnisse reproduzierbar zu machen. |
| **Evaluation und Metriken** |  |
| **Schwellenwert** | Wahrscheinlichkeitsgrenze, ab der eine Person der positiven Klasse zugeordnet wird (z. B. ab 0,5). |
| **Precision, Recall, F1** | Precision = Anteil der als positiv vorhergesagten Fälle, die tatsächlich positiv sind; Recall = Anteil der tatsächlich positiven Fälle, die erkannt werden; F1 = Mittelwert aus beiden (harmonisches Mittel). |
| **ROC-Kurve, AUROC** | ROC-Kurve = Trefferquote gegen Fehlalarmquote über alle Schwellenwerte; AUROC = Fläche darunter (0,5 = Zufall, 1 = perfekt). |
| **PR-Kurve, PR-AUC** | Precision gegen Recall über alle Schwellenwerte bzw. Fläche darunter; bei seltenen Klassen aussagekräftiger als die ROC-Kurve. |
| **Kalibrierung, Brier Score** | Kalibrierung = Übereinstimmung vorhergesagter Wahrscheinlichkeiten mit tatsächlichen Häufigkeiten; Brier Score = mittlerer quadrierter Abstand zwischen Wahrscheinlichkeit und Ergebnis (kleiner ist besser). |
| **Bootstrap-Konfidenzintervall** | Unsicherheitsbereich einer Kennzahl, ermittelt durch wiederholtes Ziehen von Stichproben aus den Daten. |
| **DeLong-Test** | Statistischer Test, ob sich die AUROC-Werte zweier Modelle auf denselben Daten signifikant unterscheiden. |
| **Erklärbarkeit und Fairness** |  |
| **Opazität** | Mangelnde Nachvollziehbarkeit, wie ein System zu seinem Ergebnis kommt („Black Box“); kann für Betroffene, Anwendende und Entwickelnde unterschiedlich ausgeprägt sein (Langer & König, 2023). |
| **Erklärbarkeit (Explainable AI)** | Verfahren, die Ergebnisse von KI-Modellen für Menschen nachvollziehbar machen. |
| **Inhärent interpretierbares Modell** | Modell, dessen Funktionsweise direkt ablesbar ist (z. B. logistische Regression, kleiner Entscheidungsbaum), im Gegensatz zu nachträglichen Erklärungen komplexer Modelle. |
| **SHAP, Shapley-Wert** | SHapley Additive exPlanations; zerlegt eine Prognose in Beiträge der einzelnen Merkmale, basierend auf dem Shapley-Wert aus der Spieltheorie (faire Aufteilung eines Gesamtergebnisses auf Beteiligte). |
| **Global und lokal erklärbar** | Global = welche Merkmale sind über alle Personen hinweg wichtig; lokal = warum erhält eine bestimmte Person diese Bewertung. |
| **TreeSHAP** | Schnelle, exakte Berechnung von SHAP-Werten für baumbasierte Modelle. |
| **Beeswarm-, Dependence-, Waterfall-Plot** | Grafiken zu SHAP: Beeswarm = Verteilung der Merkmalsbeiträge über alle Personen; Dependence = Zusammenhang zwischen Merkmalswert und Beitrag; Waterfall = Aufschlüsselung der Prognose einer einzelnen Person. |
| **Bias (Verzerrung)** | Systematische Benachteiligung oder Bevorzugung bestimmter Gruppen, oft aus historischen Daten übernommen. |
| **Fairness-Audit, Equal Opportunity, Demographic Parity** | Prüfung eines Modells auf Gruppenunterschiede; Equal Opportunity = gleiche Trefferquote für tatsächlich geeignete Personen aller Gruppen (Hardt et al., 2016); Demographic Parity = gleiche Quote positiver Vorhersagen je Gruppe. |
| **Datasheet, Model Card** | Standardisierte Dokumentation eines Datensatzes bzw. eines Modells (Herkunft, Zweck, Grenzen, Gütewerte). |
| **Synthetische Daten** |  |
| **Synthetische Daten, Datenaugmentation** | Künstlich erzeugte Datensätze, die statistisch realen Daten ähneln; Augmentation = Ergänzung realer Trainingsdaten um solche Fälle. |
| **GAN** | Generative Adversarial Network; zwei neuronale Netze im Wettstreit: Der Generator erzeugt künstliche Daten, der Diskriminator versucht, sie von echten zu unterscheiden (Goodfellow et al., 2014). |
| **CTGAN** | Conditional Tabular GAN; GAN-Variante für Tabellendaten mit gemischten Merkmalstypen (Xu et al., 2019). |
| **GReaT** | Generation of Realistic Tabular data; erzeugt Tabellendaten mit einem großen Sprachmodell (Borisov et al., 2023). |
| **Gaussian Copula, SDV** | Statistisches Verfahren, das Verteilungen der einzelnen Merkmale und ihre Zusammenhänge getrennt modelliert; im Synthetic Data Vault (SDV) als Synthesizer verfügbar. |
| **Datentreue, KS-Statistik** | Datentreue = Ähnlichkeit synthetischer und realer Daten; Kolmogorov-Smirnov-Statistik = größter Abstand zwischen zwei Verteilungen eines Merkmals. |
| **TSTR, TRTR** | Train Synthetic, Test Real bzw. Train Real, Test Real: Ein Modell wird auf synthetischen bzw. realen Daten trainiert und auf realen Daten getestet; der Vergleich zeigt den Nutzen synthetischer Daten. |
| **DCR, Membership Inference** | Distance to Closest Record = Abstand eines synthetischen Datensatzes zum ähnlichsten realen Datensatz; Membership Inference = Angriff, der herauszufinden versucht, ob eine reale Person in den Trainingsdaten enthalten war. |
| **Software und Prototyp** |  |
| **Prototyp** | Funktionsfähige Vorabversion einer Software zur Demonstration und Evaluation. |
| **Frontend, Backend, API** | Frontend = Benutzeroberfläche; Backend = Serverlogik und Datenverarbeitung; API = Programmierschnittstelle, über die beide Teile Daten austauschen. |
| **FastAPI, Streamlit** | Python-Bibliotheken: FastAPI für das Backend (API), Streamlit für interaktive Weboberflächen. |
| **Modell-Serving** | Bereitstellung eines trainierten Modells, sodass die Anwendung Prognosen abrufen kann. |
| **Reifegradstufen** | Ausbaustufen des Prototyps: Stufe 1–3 regelbasierter Soll-Ist-Abgleich, Matching-Score und Ranking; Stufe 4 KI-gestützte Potenzialprognose mit Erklärungen. |
| **Soll-Ist-Abgleich, Matching-Score, Lückenanalyse** | Vergleich des Anforderungsprofils (Soll) mit dem Profil einer Person (Ist); Matching-Score = Grad der Übereinstimmung in Punkten; Lückenanalyse = Ableitung der Kompetenzlücken als Grundlage für Entwicklungsmaßnahmen. |
| **Ampellogik** | Farbliche Einstufung des Matching-Scores: kritisch (0–59), neutral mit Auflagen (60–84), voll erfüllt (85–100). |
| **CSV, XLSX, PPT** | Dateiformate: kommagetrennte Textdatei, Excel-Arbeitsmappe, PowerPoint-Präsentation. |
| **SAP, Workday** | Verbreitete Softwaresysteme für Personalverwaltung (HR-Systeme), aus denen Daten importiert werden können. |

Tabelle 4: Glossar der Fachbegriffe und Abkürzungen

# Literaturverzeichnis

Siehe `thesis/literatur.bib`.
