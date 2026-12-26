# Paper Forensics

[简体中文](README.md) | English | [Deutsch](README_DE.md)

> Screen the credibility and research integrity of a paper before deep reading.

Paper Forensics is an agent skill for research-integrity screening of papers, preprints, theses, source data, figures, tables, citation lists and benchmarks. It supplies an audit workflow, domain checklists, evidence grading and two standalone Python scripts to surface anomalies worth investigating, not to automatically establish misconduct or detect AI-generated content.

The agent-assisted workflow also covers plagiarism and paper-mill risk, citation validity, benchmark leakage, reproducibility and provenance; these are audit topics, not capabilities implemented by both scripts.

## Philosophy

- Treat an audit as evidence preservation and hypothesis testing, not accusation. Separate errors, questionable practices, fabrication/falsification-compatible anomalies and established misconduct.
- Prefer publisher files, raw data, code, preregistration and official findings; preserve the chain from claim to original evidence.
- Recompute rather than eyeball; actively test plausible benign explanations.
- A detector hit is not proof; a missed hit does not establish validity.

## Features

| Module | Scope |
|---|---|
| Three audit modes | Quick screen, standard audit, deep audit |
| Evidence grading | Severity G0–G4 and low/medium/high confidence |
| Numeric forensics | Fixed ratios, affine relations, constant sums/differences/products, duplicate rows/columns, low numerical matrix rank, digit distributions by decimal place |
| Image forensics | Whole-image/panel reuse leads under identity, horizontal/vertical flips and 90/180/270° rotations; correlation, dHash, optional ORB |
| Domain playbooks | Ten fields: biomedical, clinical, chemistry, physics/engineering, psychology/social science/economics, mathematics, CS/AI, humanities, law, earth/environmental science |
| Evidence and reporting | False-positive controls, wording, multiple comparisons, risk labels |
| Casebook | Twelve cases or topics, including Schön, Hwang, Stapel, STAP, Wansink, paper mills and generative-AI legal citation errors; transferable tests, not guilt by analogy |

## Repository structure

- [SKILL.md](SKILL.md): skill entry point, workflow, evidence grades and report template.
- [references/casebook.md](references/casebook.md): cases and lessons.
- [references/domain-playbooks.md](references/domain-playbooks.md): ten domain checklists.
- [references/evidence-and-reporting.md](references/evidence-and-reporting.md): evidence and reporting rules.
- [references/sources-and-tools.md](references/sources-and-tools.md): databases, repositories and statistical tools.
- [scripts/numeric_forensics.py](scripts/numeric_forensics.py): numerical anomaly screening.
- [scripts/image_similarity.py](scripts/image_similarity.py): image-panel reuse candidate screening.
- [agents/openai.yaml](agents/openai.yaml): OpenAI-style skill display metadata.

## Installation

### As an agent skill

```bash
git clone https://github.com/roclee2692/paper-forensics.git
# Choose your actual host; copy only if the target skill does not already exist:
mkdir -p "$HOME/.agents/skills"
cp -r paper-forensics "$HOME/.agents/skills/"    # Codex
# Claude Code:
# mkdir -p "$HOME/.claude/skills"
# cp -r paper-forensics "$HOME/.claude/skills/"
# DeepSeek Harness:
# mkdir -p "${DSH_HOME:-$HOME/.dsh}/skills"
# cp -r paper-forensics "${DSH_HOME:-$HOME/.dsh}/skills/"
```

The skill is described by the `SKILL.md` frontmatter (`name: paper-forensics`). Discovery depends on the host/version. Codex also supports project-level `.agents/skills/`; older versions may use `~/.codex/skills/`. If the skill is not discovered, reopen the session and check the host configuration. See [Codex skills](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills), [Claude Code skills](https://code.claude.com/docs/en/skills) and [DeepSeek Harness skill filesystem](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/skill/skill-filesystem/README.md).

### Standalone Python scripts

```bash
cd paper-forensics
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install numpy pandas scipy openpyxl opencv-python
# For legacy .xls: python -m pip install xlrd

python scripts/numeric_forensics.py DATA.xlsx --sheet "Sheet1" --out audit.json
python scripts/numeric_forensics.py DATA.csv --out audit.json
python scripts/image_similarity.py panels/ --out image_pairs.csv
```

| Script | Dependencies and inputs |
|---|---|
| Numeric scan | numpy, pandas, scipy; CSV, TSV (and tab-separated TXT); Excel .xlsx/.xlsm requires openpyxl, .xls requires xlrd. Omitting `--sheet` scans all Excel sheets. See [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html). |
| Image screen | numpy, opencv-python (or opencv-python-headless for a GUI-free environment, not both); recursively reads supported PNG, JPEG, TIFF, BMP, WebP and converts to grayscale. Supply extracted panels, not a full PDF. |

## Usage

Ask the agent, for example:

- “Screen this paper for fabrication-compatible anomalies: <DOI / PDF / preprint link>.”
- “Check whether the independently measured values in this table have unusual deterministic relations.”
- “Screen these image panels for possible reuse.”

The host agent selects a sufficient mode, acquires authorized materials and prepares a structured report following [SKILL.md](SKILL.md). The Python scripts do not automatically retrieve papers, verify citations, reproduce an entire study or assign G0–G4 grades.

## Method limits and verification

- **Numbers:** pairwise analysis defaults to at least four usable observations and retains at most 80 numeric columns; decimal-digit diagnostics require at least 50 finite numeric values. Inspect each JSON sheet for an `error` entry. Normalization, derived variables, shared controls and rounding can legitimately produce these patterns. Interpret digit uniformity only with measurement precision and multiple comparisons in mind.
- **Images:** by default the script considers the first 300 sorted paths, skips unreadable images and writes at most 200 candidate pairs. Correlation is absolute; dHash and ORB are heuristic, and ORB matches are not geometrically verified. A single threshold can admit a candidate, rather than requiring joint confirmation. This is not a dedicated splice-localization, AI-generation or comprehensive crop-reuse detector.
- **Low-information images:** two flat grayscale panels with different intensity can have identical dHash values. Exclude and record blank/low-information panels before screening; then verify candidates against originals, scale bars, experimental labels and shared controls. Truncated candidates are not exhaustive.
- **Synthetic smoke check:** Python 3.12, numpy 2.3.5, pandas 2.2.3, scipy 1.17.0, openpyxl 3.1.5 and opencv-python-headless 5.1.0.95: the same six-row CSV/XLSX yielded identical results and detected y = 3x. A generated image and its horizontal flip were flagged, and two distinct flat gray panels were also flagged at dHash distance 0 (correlation and ORB both 0). These verify script behavior, not accuracy, real-paper auditing or full host integration.

## Evidence grading

- **G0:** no material anomaly in performed checks, not proof of validity.
- **G1:** reporting or data-management issue.
- **G2:** reproducible anomaly.
- **G3:** strong fabrication/falsification-compatible pattern.
- **G4:** established misconduct or unreliable record, requiring corresponding official findings or direct provenance evidence.

Attach low/medium/high confidence to each finding. See [evidence and reporting rules](references/evidence-and-reporting.md).

## Disclaimer

This is an analytical aid for research-integrity screening, not an adjudicator of misconduct. Do not use detector outputs alone to accuse individuals; inspect original evidence, rule out reasonable explanations and rely on applicable institutional findings or conclusive provenance evidence.

## License

MIT — see [LICENSE](LICENSE).
