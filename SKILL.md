---
name: paper-forensics
description: Audit the credibility and research integrity of academic papers before deep reading. Use when asked to check whether a paper, preprint, thesis, dataset, figure, table, citation list, benchmark, or source-data package shows signs of fabrication, falsification, plagiarism, paper-mill production, AI-generated content, statistical inconsistency, image reuse/manipulation, benchmark leakage, irreproducibility, or suspicious provenance. Supports biomedical, chemistry, physics, engineering, psychology/social science, economics, mathematics, computer science/AI, humanities/history, and legal scholarship.
---

# Paper Forensics

Treat every audit as an evidence-preservation and hypothesis-testing task, not an accusation task. The goal is to find reproducible anomalies, estimate integrity risk, and identify the next decisive check.

## Core rules

1. Separate **error**, **questionable practice**, **fabrication-compatible anomaly**, and **established misconduct**.
2. Never infer intent from a suspicious pattern alone. Use “consistent with”, “requires explanation”, or “strongly suggests deterministic derivation” unless an official investigation or direct provenance evidence establishes misconduct.
3. Prefer publisher files, repositories, institutional findings, raw data, code, preregistration, and primary sources over commentary.
4. Preserve the evidence chain: `claim -> figure/table -> source data -> raw artifact -> transformation/analysis -> published result`.
5. Recompute rather than eyeball whenever possible. Report exact equations, residuals, hashes, coordinates, sample IDs, accession IDs, and file names.
6. A failed detector is not exculpatory. Good PRNGs, generative AI, and careful manipulation can evade simple digit/image tests.
7. A detector hit is not proof. Normalization, repeated controls, shared samples, rounding, software export behavior, and legitimate reuse can create false positives.
8. Do not use Benford's law unless the data-generating process and numerical range justify it.
9. Do not call a paper “fake” solely because it is irreproducible or statistically weak.
10. Before escalating a finding, actively search for the most plausible benign explanation and test it.

## Audit modes

Choose the lightest mode that answers the user.

### Quick screen

Use for “Should I trust/read this paper?”

1. Identify DOI/title/version and research domain.
2. Check retraction, correction, expression of concern, PubPeer or equivalent post-publication discussion, and data/code availability.
3. Read abstract, methods, figure legends, data-availability statement, author contributions, and 2–4 conclusion-critical figures.
4. Run fast consistency checks: sample counts, units, precision, duplicated values, impossible percentages, citation existence, and obvious figure reuse.
5. Return a short risk summary and the 1–3 highest-value next checks.

### Standard audit

Use for a serious paper-integrity review.

1. Acquire the article PDF/HTML, supplements, source data, raw-data repository records, code, preregistration/protocol, corrections/retractions, and peer-review history when public.
2. Build a claim-to-evidence map for the paper's 3–6 central claims.
3. Route each evidence type through the relevant domain playbook in `references/domain-playbooks.md`.
4. Run `scripts/numeric_forensics.py` on tabular numeric source data when appropriate.
5. Extract candidate image panels and run `scripts/image_similarity.py` when duplicate/reuse questions are relevant.
6. Recompute summary statistics and reported transformations from raw/source data.
7. Verify citations and claimed precedents against primary sources.
8. Search for cross-paper reuse by the same group when a strong local anomaly exists.
9. Produce the report using the evidence grades below.

### Deep audit

Use when the user asks whether a specific central claim survives forensic scrutiny.

1. Reproduce the full analysis from raw data/code where possible.
2. Compare paper, supplement, repository, preprint, thesis, patent, conference version, and correction history for version drift.
3. Inspect file metadata and experiment identifiers where legitimately available.
4. Test alternative benign explanations quantitatively.
5. Request or identify missing decisive artifacts: instrument export, uncropped blot, microscopy originals, flow cytometry FCS, qPCR plate export, mass-spec RAW/mzML, sequencing FASTQ, simulation logs, training/evaluation code, benchmark predictions, archive call slips, or court docket documents.
6. State what is proven, what is merely suspicious, and what evidence would change the conclusion.

## Acquisition order

Prefer this order:

1. Publisher/version-of-record page and Crossmark status.
2. Official retraction/correction/expression-of-concern notices.
3. Supplementary/source-data files and unprocessed figures.
4. Domain repositories: GEO/SRA/ENA, PRIDE/MassIVE, PDB/EMDB, Dryad, Zenodo, Figshare, OSF, institutional repositories, clinical-trial registries, code repositories, benchmark leaderboards.
5. Preregistration, protocols, peer-review reports, thesis/preprint/patent versions.
6. PubPeer and reputable integrity commentary as leads, never as the sole proof.
7. Institutional/ORI-style investigation reports for established findings.

If a referenced file is available, inspect the file itself rather than relying on a screenshot or secondary summary.

## Evidence grading

Use both **severity** and **confidence**.

- **G0 — no material signal found:** no important anomaly found in the checks actually performed. Never claim the paper is proven valid.
- **G1 — reporting/data-management issue:** typo, copy/paste checklist error, inconsistent label, missing metadata, weak reproducibility documentation.
- **G2 — reproducible anomaly:** impossible arithmetic, citation nonexistent, source-data mismatch, duplicated panel, inconsistent sample count, impossible summary statistic.
- **G3 — strong fabrication/falsification-compatible pattern:** repeated deterministic construction of supposedly independent raw measurements; transformed reuse across experiments; fabricated-looking sample identities; raw-to-figure mismatch affecting a central claim; systematic result-shaping with no legitimate pipeline explanation.
- **G4 — established misconduct/unreliable record:** official institutional/regulatory finding, retraction explicitly for fabrication/falsification, admitted fabrication, or direct provenance evidence that establishes substitution/fabrication.

Confidence: `low / medium / high`. A G3 finding can still have medium confidence if source provenance is incomplete.

Read `references/evidence-and-reporting.md` before making a G3/G4 statement about named researchers.

## Universal forensic tests

Apply only when relevant.

### Provenance and reproducibility

- Does the stated repository accession exist, and is it public?
- Do sample IDs, dates, conditions, and counts agree across paper, supplement, source data, and repository?
- Can each key plotted point be traced to a raw observation?
- Are raw files missing only for the decisive experiment?
- Are repository timestamps implausibly late or inconsistent with the paper history?
- Does code reproduce reported tables/figures from the deposited data?

### Numerical structure

Look for:

- impossible arithmetic or summary statistics;
- exact/near-exact column scaling `Y = kX` across supposedly independent measurements;
- affine generation `Y = aX + b` with near-zero residuals;
- complements or constant sums/products appearing across many unrelated rows;
- repeated decimal tails, copied blocks, low effective matrix rank, or identical residual patterns;
- precision exceeding instrument/export precision without an explained transformation;
- suspiciously identical coefficients of variation or error structures;
- p-values inconsistent with test statistics/degrees of freedom;
- means impossible for integer-valued scales and stated `n` (GRIM-type checks);
- distributions too clean, too smooth, or missing expected batch/measurement structure.

Do not interpret random-looking decimal tails as evidence by themselves. A good RNG is designed to look statistically ordinary. Instead test whether low-order digits obey the *measurement pipeline*.

### Images

Look for:

- duplicated microscopy fields, Western blot bands/lanes, gels, histology, spectra, or flow plots;
- reuse under crop, rotation, reflection, contrast, gamma, stretching, or relabeling;
- repeated local noise/background patterns;
- abrupt splice boundaries or inconsistent backgrounds;
- inconsistent scale bars, cell morphology, lane spacing, marker placement, or aspect ratio;
- “too clean” paper-mill-style blots or flow panels;
- AI-generation artifacts, but do not rely on visual AI detectors alone.

Prefer source images and raw acquisition formats. Generative image synthesis can defeat classic duplicate detectors; provenance is stronger than “AI-looking” appearance.

### Citations and text

- Verify every load-bearing citation exists and supports the claimed proposition.
- Check DOI/title/author/year consistency and retraction status.
- Search for invented references, fabricated quotations, incorrect page/pin cites, and citation laundering.
- Search unusual phrases and “tortured phrases”; treat them as paper-mill/paraphrasing signals, not proof of fabricated data.
- Detect large uncited overlaps, translated plagiarism, and suspicious template reuse across papers.

### Experimental-design consistency

- Reconcile `n`, biological vs technical replicates, exclusions, randomization, blinding, controls, and statistical tests.
- Check whether a “raw” value is actually normalized/derived.
- Verify that claimed independent replicates are truly independent.
- Reconstruct the transformation chain and ask whether the reported raw/source values could have arisen from it.

## Domain routing

Read `references/domain-playbooks.md` for the relevant field. At minimum:

- biomedical/biochemistry: blots, microscopy, qPCR, flow, omics, animal/clinical data;
- chemistry/materials: spectra, chromatograms, elemental analysis, yields, microscopy, diffraction;
- physics/engineering: detector traces, noise, calibration, uncertainty, repeated curves, simulations;
- psychology/social/economics: GRIM/GRIMMER/SPRITE-style consistency, p-values, surveys, randomization, preregistration;
- mathematics/theory: proof dependencies, theorem provenance, computer-assisted proof artifacts, independent formal verification;
- computer science/AI: benchmark leakage, test contamination, seed cherry-picking, hidden prompt/data leakage, fake ablations, impossible compute/throughput, evaluation-code mismatch;
- humanities/history: archival existence, quotations, editions, call numbers, chronology, invented sources, plagiarism;
- law: case/statute existence, quotations, holdings, subsequent history, docket/pin-cite verification, empirical legal datasets.

## “Intentional small errors” / strategic-opacity hypothesis

A typo can be accidental. It can also, in principle, obstruct replication. Never infer sabotage from the typo itself.

Escalate this hypothesis only when errors are **selectively concentrated in replication-critical information** such as primer sequences, reagent catalog numbers, concentrations, timing, model versions, seed selection, dataset split, instrument settings, archive call numbers, or legal citations.

Test for corroboration:

1. Does a later paper, patent, thesis, protocol, repository file, or conference version contain the correct detail?
2. Do multiple independent “errors” all make replication fail in the same direction?
3. Did reviewers/authors previously identify the problem without correcting it?
4. Are cosmetic details accurate while only decisive procedural details are wrong/missing?
5. Is the raw/code record available enough to distinguish typo from deliberate misdirection?

Without corroborating evidence, report: **“replication-critical inconsistency; intent indeterminate.”**

## Automated scripts

### Numeric scan

Run:

```bash
python scripts/numeric_forensics.py DATA.xlsx --sheet "Sheet1" --out audit.json
```

or:

```bash
python scripts/numeric_forensics.py DATA.csv --out audit.json
```

Inspect flags for fixed ratios, affine relations, constant sums/differences, duplicates, low rank, digit heaping, and extreme correlations. Always verify flagged cells against the original file and experimental meaning.

### Image duplicate/reuse scan

Extract candidate panels into a directory, then run:

```bash
python scripts/image_similarity.py panels/ --out image_pairs.csv
```

Review the highest-scoring pairs manually. The script is a triage detector, not a verdict engine.

## Famous-case priors

Read `references/casebook.md` when you need known misconduct patterns or detector ideas. Do not reason “this looks like Schön/Stapel, therefore fraud.” Use cases only to generate falsifiable checks.

## Report structure

Use this default structure:

```markdown
# Paper integrity audit: [title / DOI]

## Bottom line
- Integrity risk: Low / Moderate / High / Critical
- Highest evidence grade: G0–G4
- Confidence: low / medium / high
- One-sentence conclusion

## What I checked
[files, versions, repositories, figures, tables, code, notices]

## Findings
### Finding 1 — [G# | confidence]
- Observation:
- Reproduction/calculation:
- Benign explanations tested:
- Why it matters:
- Decisive next evidence:

## Domain-specific checks
[brief results]

## Missing evidence / limitations
[what prevents stronger conclusions]

## Recommended next actions
[highest-value checks only]
```

When the user wants only a pre-read screen, compress this to the bottom line, 3–6 findings, and next actions.

## Resources

- `references/evidence-and-reporting.md`: language, evidence thresholds, false-positive controls, and escalation rules.
- `references/domain-playbooks.md`: field-specific fraud modes and checks.
- `references/casebook.md`: famous cases and transferable forensic lessons.
- `references/sources-and-tools.md`: repositories, integrity databases, and external tools.
- `scripts/numeric_forensics.py`: general numerical anomaly scan.
- `scripts/image_similarity.py`: transformed whole-image/panel similarity triage.
