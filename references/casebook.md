# Famous research-integrity cases and transferable lessons

Use these cases as pattern libraries, not guilt-by-analogy.

## 1. Jan Hendrik Schon — condensed-matter physics / Bell Labs (2002)

**Established finding:** Bell Labs' independent committee concluded scientific misconduct in 16 of 24 examined allegations.

**Mechanisms:** substitution of whole/single/partial data curves for different materials or devices; implausible precision; in at least one case an “experimental” data set was effectively a theoretical curve; primary data and systematic lab records were largely unavailable.

**Detection lesson:** overlay curves across papers/conditions, compare noise and residuals, test precision against physical/instrument limits, and insist on raw traces/device provenance.

Primary report: https://w.astro.berkeley.edu/~kalas/ethics/documents/schoen.pdf

## 2. Woo Suk Hwang — stem-cell cloning / Seoul National University (2005–2006)

**Established finding:** SNU found the claimed 11 patient-specific ES-cell lines were not established as reported; DNA fingerprints, photographs, teratoma/embryoid-body and related results in the 2005 paper were fabricated. The 2004 cloning claim also failed identity testing.

**Mechanisms:** fabricated/substituted cell identities, fabricated DNA fingerprinting and image evidence, inaccurate egg-use reporting.

**Detection lesson:** biological identity is powerful. Re-genotype samples independently, compare mitochondrial/nuclear markers, check cell-line provenance, and use orthogonal assays rather than only image inspection.

SNU summary: https://en.snu.ac.kr/snunow/snu_media/news?bbsidx=71497&md=v

## 3. Diederik Stapel — social psychology (2011–2012)

**Established finding:** Tilburg/Groningen/Amsterdam committees found extensive use of fictitious data across a large publication record; the final review identified many fraudulent papers and dissertations.

**Mechanisms:** datasets were generated or altered and delivered to collaborators/students as if collected empirically; patterns were often “too good” and underlying data collection could not be traced.

**Detection lesson:** demand provenance from participant recruitment to row-level data; test whether distributions, correlations, condition effects, and sample structures are plausible; compare files/versions and interview data collectors when doing institutional investigation.

Final report: https://www.tilburguniversity.edu/sites/default/files/download/Final%20report%20Flawed%20Science_2.pdf

## 4. Haruko Obokata / STAP — cell biology (2014)

**Established finding:** RIKEN found research misconduct including falsified image construction; later genomic work showed several purported STAP lines had origins inconsistent with the claims and were linked to ES-cell lines/contamination.

**Mechanisms:** image composition/misrepresentation and sample/cell-line identity problems.

**Detection lesson:** combine image forensics with genotype/SNP provenance and independent replication. Identity testing can resolve ambiguities that images cannot.

RIKEN reports: https://www3.riken.jp/stap/e/f1document1.pdf and https://www3.riken.jp/stap/e/c13document5.pdf

## 5. Andrew Wakefield et al. — clinical reporting / MMR paper (1998; retracted 2010)

**Established record:** The Lancet fully retracted the paper after GMC findings; the retraction states that claims including consecutive referral and ethics approval were false.

**Mechanisms:** inaccurate reporting of recruitment/ethics and serious professional-conduct issues; this case illustrates that integrity failure can be about cohort construction and ethics, not only image/data fabrication.

**Detection lesson:** compare manuscript claims with medical records, ethics approvals, recruitment logs, funding/conflict disclosures, and protocol chronology.

Lancet retraction DOI: 10.1016/S0140-6736(10)60175-4

## 6. Brian Wansink — behavioral science (2018)

**Established finding:** Cornell found academic misconduct including misreporting research data, problematic statistical techniques, failure to document/preserve results, and inappropriate authorship.

**Mechanisms:** data/reporting and statistical-practice failures rather than one simple forged-image mechanism.

**Detection lesson:** re-run statistics from raw data, track exploratory degrees of freedom, verify dataset provenance/versioning, and audit authorship/data custody.

Cornell statement: https://news.cornell.edu/stories/2018/09/provost-issues-statement-wansink-academic-misconduct-investigation

## 7. Eric Poehlman — aging/obesity research

**Established finding:** U.S. ORI/institutional proceedings documented fabricated/falsified longitudinal physiological data, including altered values and fabricated trends.

**Mechanisms:** spreadsheet-level editing, reversal/invention of measurements, false sample counts/trends.

**Detection lesson:** preserve version history and raw instrument/clinical records; compare spreadsheets over time; deterministic “trend shaping” can be exposed by provenance diffs.

ORI case: https://ori.hhs.gov/case-summary-eric-t-poehlman

## 8. Andrew J. Dannenberg-related ORI finding — biomedical image reuse (2023)

**Established finding:** ORI found falsified/fabricated Western blot data reused with manipulation/relabeling across numerous figure panels and papers.

**Mechanisms:** reused bands/lanes, duplicated panels, transformations to conceal similarity.

**Detection lesson:** scan within and across papers under flip/rotation/contrast/crop transformations; local background/noise often survives relabeling.

Federal Register notice: https://ori.hhs.gov/sites/default/files/2023-09/Dannenberg%20FRN%202023-19779.pdf

## 9. Potts-Kant — biomedical instrument data

**Established finding:** ORI reported intentional falsification/fabrication in many figures, including changing numerical values in flexiVent datasets or fabricating datasets.

**Mechanisms:** direct alteration/fabrication of instrument-generated numerical data.

**Detection lesson:** “machine generated” does not mean authentic. Preserve native instrument exports, audit timestamps/checksums, compare processed files to raw outputs, and inspect impossible repetitions/metadata.

ORI case: https://ori.hhs.gov/content/case-summary-potts-kant-erin-n

## 10. AI-generated scientific figure retraction — Frontiers (2024)

**Established record:** Frontiers retracted a review article after concerns about AI-generated figures and stated it did not meet editorial/scientific rigor standards.

**Mechanism:** generative-AI imagery in a scientific article; obvious semantic/anatomical/text artifacts drew attention.

**Detection lesson:** current generative models can produce much cleaner images than this famous example. Visual oddities are only a lead; require provenance/raw acquisition data, figure-generation disclosure, and consistency with the claimed instrument/process.

Retraction: https://doi.org/10.3389/fcell.2024.1386861

## 11. Paper mills / tortured phrases — industrialized misconduct

COPE/STM describe commercial manufacture of manuscripts, authorship-for-sale, and systematic manipulation of publication processes. “Tortured phrases” and synthetic text are useful screening signals, especially when combined with reused images, odd citations, templated figures, authorship anomalies, and peer-review manipulation.

**Detection lesson:** use graph-level and portfolio-level signals, not only paper-local tests: coauthor networks, repeated templates, reviewer/address patterns, reused figures, citation clusters, sale listings, and linguistic fingerprints.

COPE/STM: https://publicationethics.org/guidance/research-and-reports/paper-mills-research
Problematic Paper Screener: https://pps.irit.fr/

## 12. Mata v. Avianca — generative-AI legal hallucinations (2023, not an academic-fraud case)

A U.S. federal court sanctioned lawyers after ChatGPT-generated filings included nonexistent cases and fabricated judicial material. This is not a research-misconduct case, but it is a clean demonstration of a modern failure mode directly relevant to legal scholarship.

**Detection lesson:** never “verify” a legal authority by asking the same generative model again. Open the primary case/docket, verify quotation and pin cite, and check subsequent history.

Court order: https://www.nhd.uscourts.gov/sites/default/files/pdf/Mata-v-Avianca-sanctions-order.PDF

# Cross-case recurring features

- decisive evidence controlled by one person or one unreviewed pipeline;
- missing raw records or weak sample/version tracking;
- spectacular claims with unusually clean data;
- exact reuse or deterministic transformation hidden by relabeling;
- sample identity that fails independent genetic/provenance checks;
- multiple small inconsistencies clustering around the central claim;
- inability to reproduce coupled with missing provenance;
- publication-system manipulation (paper mills, fake review, authorship sale);
- post hoc explanations that change as anomalies are tested.

None is proof alone. Strong cases usually combine independent evidence classes.
