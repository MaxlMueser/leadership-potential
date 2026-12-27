---
name: streamlit-ui
description: UI- und Interaktionsdesign der Streamlit-Oberfläche – Seitenstruktur, Ampel, KI-Kennzeichnung, Texte, Barrierefreiheit. Use when building or changing pages, components or styles in src/lp/ui.
paths:
  - "src/lp/ui/**"
  - ".streamlit/**"
user-invocable: false
---

# Streamlit UI

## Seiten (Multipage, `src/lp/ui/pages/`)
Inhalt und Aufbau stehen in `docs/ui-vorgaben.md`. 1 Dashboard · 2 Kandidat/in · 3 Qualistand (Roadmap) · 4 Suchprofile · 5 Upload · 6 Feedback · 7 Maßnahmen · 8 Schulungssuche · 9 Export · 10 Modell · 11 Administration. Rollen bestimmen sichtbare Seiten; die API prüft trotzdem jede Aktion.

## Gestaltung
- Ampelfarben mit Text und Symbol, nie nur Farbe: grün `#2E7D32` „voll erfüllt“, gelb `#F9A825` „neutral mit Auflagen“, rot `#C62828` „kritisch“, grau `#616161` „nicht bewertbar“.
- Jede Prognose zeigt ein Badge „KI-generiert – die Entscheidung trifft ein Mensch“ und daneben den regelbasierten Score.
- Ohne aktives Modell: Hinweis „Kein Modell aktiv“ an der Stelle der Prognose; Regel-Score, Ampel und Maßnahmen bleiben sichtbar. Demodaten sind als solche gekennzeichnet.
- Wahrscheinlichkeiten als Prozent mit einer Nachkommastelle plus Einordnung; SHAP als horizontaler Waterfall mit fachlichen Merkmalsnamen.
- Fachbegriffe (AUROC, SHAP, Matching-Score) mit `help=`-Tooltip aus dem Glossar.
- Formulierungen entwicklungsorientiert: „Entwicklungsfeld“, „Stärke“, „empfohlene Maßnahme“.
- Alle Texte Deutsch, zentral in `src/lp/ui/texts.py`.

## Technik
- Roadmap mit `plotly.express.timeline`, Heute-Linie über `add_vline`; Ring- und Balkendiagramme mit plotly.
- Themengebiete, Kriterien und Dimensionen kommen über die API aus `configs/criteria.yaml`, nie fest im UI-Code.
- API-Client in `src/lp/ui/client.py` (httpx, Token in `st.session_state`); Seiten rufen nur den Client.
- `st.cache_data` mit kurzer TTL für Listen; nach Schreibaktionen Cache leeren.
- Lange Aktionen: Job starten, Status mit `st.status` anzeigen, pollen.
- UI-Tests mit `streamlit.testing.v1.AppTest` gegen einen gemockten Client.
