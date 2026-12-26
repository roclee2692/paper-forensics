# Paper Forensics – Prüfung wissenschaftlicher Integrität

[简体中文](README.md) | [English](README_EN.md) | Deutsch

> Glaubwürdigkeit und wissenschaftliche Integrität einer Arbeit vor der vertieften Lektüre prüfen.

Paper Forensics ist ein Agent-Skill zur Integritätsprüfung wissenschaftlicher Arbeiten, Preprints, Abschlussarbeiten, Quelldaten, Abbildungen, Tabellen, Literaturverzeichnisse und Benchmarks. Er enthält einen Prüfablauf, fachspezifische Checklisten, Evidenzstufen und zwei eigenständig nutzbare Python-Skripte. Ziel sind überprüfbare Auffälligkeiten, nicht die automatische Feststellung wissenschaftlichen Fehlverhaltens oder KI-generierter Inhalte.

Der agentengestützte Prüfablauf umfasst außerdem Plagiats- und Paper-Mill-Risiken, die Gültigkeit von Zitaten, Benchmark-Leakage, Reproduzierbarkeit und Herkunftsnachweise; dies sind Prüfthemen, keine in beiden Skripten implementierten Funktionen.

## Grundprinzipien

- Prüfung als Beweissicherung und Hypothesenprüfung, nicht als Anschuldigung; Fehler, fragwürdige Praktiken, mit Fälschung oder Erfindung vereinbare Auffälligkeiten und nachgewiesenes Fehlverhalten unterscheiden.
- Verlagsdateien, Rohdaten, Code, Präregistrierungen und offizielle Feststellungen bevorzugen; die Evidenzkette von der Behauptung bis zum Originalnachweis dokumentieren.
- Nachrechnen statt bloß betrachten; plausible harmlose Erklärungen aktiv prüfen.
- Ein Treffer ist kein Beweis, ein ausbleibender Treffer kein Nachweis der Gültigkeit.

## Funktionen

| Modul | Umfang |
|---|---|
| Drei Prüfmodi | Schnellprüfung, Standardprüfung, vertiefte Prüfung |
| Evidenzbewertung | Schweregrad G0–G4 und niedriges/mittleres/hohes Vertrauen |
| Numerische Forensik | Feste Verhältnisse, affine Beziehungen, konstante Summen/Differenzen/Produkte, doppelte Zeilen/Spalten, geringer numerischer Matrixrang, Ziffernverteilungen je Dezimalstelle |
| Bildforensik | Hinweise auf Wiederverwendung ganzer Bilder/Bildfelder ohne Transformation, mit horizontaler/vertikaler Spiegelung oder Drehung um 90/180/270°; Korrelation, dHash, optional ORB |
| Fachleitfäden | Zehn Gebiete: Biomedizin, Klinik, Chemie, Physik/Ingenieurwesen, Psychologie/Sozialwissenschaften/Ökonomie, Mathematik, Informatik/KI, Geisteswissenschaften, Recht, Geo-/Umweltwissenschaften |
| Evidenz und Bericht | Kontrolle von Fehlalarmen, Formulierungen, Mehrfachvergleiche und Risikokategorien |
| Fallbuch | Zwölf Fälle oder Themen, darunter Schön, Hwang, Stapel, STAP, Wansink, Paper Mills sowie KI-generierte fehlerhafte juristische Zitate; übertragbare Prüfmethoden, keine Schuldzuweisung durch Analogie |

## Repository-Struktur

- [SKILL.md](SKILL.md): Einstiegspunkt, Prüfablauf, Evidenzstufen und Berichtsvorlage.
- [references/casebook.md](references/casebook.md): Fälle und Erkenntnisse.
- [references/domain-playbooks.md](references/domain-playbooks.md): zehn fachbezogene Checklisten.
- [references/evidence-and-reporting.md](references/evidence-and-reporting.md): Evidenz- und Berichtsregeln.
- [references/sources-and-tools.md](references/sources-and-tools.md): Datenbanken, Repositorien und statistische Werkzeuge.
- [scripts/numeric_forensics.py](scripts/numeric_forensics.py): numerische Auffälligkeiten.
- [scripts/image_similarity.py](scripts/image_similarity.py): mögliche Wiederverwendung von Bildfeldern.
- [agents/openai.yaml](agents/openai.yaml): Anzeigemetadaten im OpenAI-Stil.

## Installation

### Als Agent-Skill

```bash
git clone https://github.com/roclee2692/paper-forensics.git
# Passenden Host wählen; nur kopieren, wenn der Skill dort noch nicht existiert:
mkdir -p "$HOME/.agents/skills"
cp -r paper-forensics "$HOME/.agents/skills/"    # Codex
# Claude Code:
# mkdir -p "$HOME/.claude/skills"
# cp -r paper-forensics "$HOME/.claude/skills/"
# DeepSeek Harness:
# mkdir -p "${DSH_HOME:-$HOME/.dsh}/skills"
# cp -r paper-forensics "${DSH_HOME:-$HOME/.dsh}/skills/"
```

Der Skill wird durch die Frontmatter in `SKILL.md` beschrieben (`name: paper-forensics`). Die Erkennung hängt vom Host und seiner Version ab. Codex unterstützt auch das projektbezogene Verzeichnis `.agents/skills/`; ältere Versionen können `~/.codex/skills/` nutzen. Wird der Skill nicht erkannt, Sitzung erneut öffnen und Host-Konfiguration prüfen. Siehe [Codex Skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills), [Claude Code Skills](https://code.claude.com/docs/en/skills) und [DeepSeek Harness Skill-Dateisystem](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md).

### Eigenständige Python-Skripte

```bash
cd paper-forensics
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install numpy pandas scipy openpyxl opencv-python
# Für ältere .xls-Dateien: python -m pip install xlrd

python scripts/numeric_forensics.py DATA.xlsx --sheet "Sheet1" --out audit.json
python scripts/numeric_forensics.py DATA.csv --out audit.json
python scripts/image_similarity.py panels/ --out image_pairs.csv
```

| Skript | Abhängigkeiten und Eingaben |
|---|---|
| Numerische Suche | numpy, pandas, scipy; CSV, TSV (auch tabulatorgetrennte TXT-Dateien); Excel .xlsx/.xlsm benötigt openpyxl, .xls benötigt xlrd. Ohne `--sheet` werden alle Excel-Tabellenblätter untersucht. Siehe [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html). |
| Bildprüfung | numpy, opencv-python (oder opencv-python-headless ohne GUI, nicht beide); rekursives Einlesen unterstützter PNG-, JPEG-, TIFF-, BMP-, WebP-Dateien und Umwandlung in Graustufen. Einzelne extrahierte Bildfelder statt kompletter PDF-Dateien verwenden. |

## Verwendung

Beispiele für Fragen an den Agenten:

- „Prüfe diese Arbeit auf Auffälligkeiten, die mit Datenfälschung vereinbar sind: <DOI / PDF / Preprint-Link>.“
- „Prüfe die unabhängig gemessenen Werte dieser Tabelle auf ungewöhnliche deterministische Beziehungen.“
- „Untersuche diese Bildfelder auf mögliche Wiederverwendung.“

Der Host-Agent wählt einen ausreichenden Prüfmodus, beschafft zugängliche und autorisierte Unterlagen und erstellt einen strukturierten Bericht nach [SKILL.md](SKILL.md). Die Skripte rufen keine Arbeiten automatisch ab, prüfen keine Zitate, reproduzieren keine vollständige Studie und vergeben keine G0–G4-Einstufung.

## Methodische Grenzen und Überprüfung

- **Zahlen:** Paaranalysen benötigen standardmäßig mindestens vier nutzbare Beobachtungen; maximal 80 numerische Spalten werden berücksichtigt. Dezimalziffern-Diagnostik benötigt mindestens 50 endliche Zahlenwerte. Jedes JSON-Tabellenblatt auf einen `error`-Eintrag kontrollieren. Normalisierung, abgeleitete Variablen, gemeinsame Kontrollen und Rundung können solche Muster legitim erzeugen. Messgenauigkeit und Mehrfachvergleiche bei der Interpretation der Ziffernverteilung berücksichtigen.
- **Bilder:** Standardmäßig werden die ersten 300 sortierten Pfade berücksichtigt, unlesbare Bilder übersprungen und maximal 200 Kandidatenpaare ausgegeben. Die Korrelation wird betragsmäßig verwendet; dHash und ORB sind Heuristiken, ORB-Treffer werden nicht geometrisch überprüft. Ein einzelner erreichter Schwellenwert genügt für die Auswahl, statt eine gemeinsame Bestätigung zu verlangen. Kein spezialisiertes Verfahren zur Lokalisierung von Montagen, zur Erkennung KI-generierter Bilder oder zur vollständigen Erkennung wiederverwendeter Ausschnitte.
- **Informationsarme Bilder:** Zwei gleichmäßig graue Bildfelder unterschiedlicher Helligkeit können denselben dHash haben. Leere und informationsarme Felder vor der Prüfung dokumentiert ausschließen; Kandidaten mit Originalbildern, Maßstabsbalken, Versuchskennzeichnungen und gemeinsamen Kontrollen abgleichen. Die begrenzte Kandidatenliste ist nicht vollständig.
- **Synthetischer Funktionstest:** Python 3.12, numpy 2.3.5, pandas 2.2.3, scipy 1.17.0, openpyxl 3.1.5 und opencv-python-headless 5.1.0.95: identische CSV-/XLSX-Daten mit sechs Zeilen lieferten identische Ergebnisse und erkannten y = 3x. Ein erzeugtes Bild und seine horizontale Spiegelung wurden markiert, ebenso zwei unterschiedliche einfarbige graue Bildfelder bei dHash-Abstand 0 (Korrelation und ORB jeweils 0). Das bestätigt das Skriptverhalten, nicht die Erkennungsgenauigkeit, die Prüfung realer Arbeiten oder eine vollständige Host-Integration.

## Evidenzstufen

- **G0:** keine wesentlichen Auffälligkeiten in den ausgeführten Prüfungen; kein Gültigkeitsnachweis.
- **G1:** Berichts- oder Datenmanagementproblem.
- **G2:** reproduzierbare Auffälligkeit.
- **G3:** starkes, mit Erfindung oder Verfälschung vereinbares Muster.
- **G4:** nachgewiesenes Fehlverhalten oder unzuverlässiger wissenschaftlicher Datensatz, gestützt durch einschlägige offizielle Feststellungen oder direkte Herkunftsnachweise.

Jede Feststellung erhält zusätzlich eine niedrige, mittlere oder hohe Vertrauensstufe. Siehe [Evidenz- und Berichtsregeln](references/evidence-and-reporting.md).

## Haftungshinweis

Das Projekt unterstützt die wissenschaftliche Integritätsprüfung analytisch, entscheidet aber nicht über Fehlverhalten. Einzelne Personen dürfen nicht allein aufgrund von Detektorausgaben beschuldigt werden. Originalnachweise prüfen, plausible Erklärungen ausschließen und einschlägige institutionelle Feststellungen oder eindeutige Herkunftsnachweise heranziehen.

## Lizenz

MIT – siehe [LICENSE](LICENSE).
