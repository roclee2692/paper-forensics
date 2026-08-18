# Sources and tools

## Integrity/status checks

- Publisher version-of-record and Crossmark.
- Crossref metadata; Crossref includes Retraction Watch data in relevant services.
- PubMed retraction/correction notices for biomedical papers.
- PubPeer for post-publication leads; verify claims independently.
- Retraction Watch database/search where accessible.
- ORI case summaries for U.S. PHS-funded established misconduct findings: https://ori.hhs.gov/content/case_summary
- COPE guidance and paper-mill resources: https://publicationethics.org/
- STM Integrity Hub: https://stm-assoc.org/what-we-do/strategic-areas/research-integrity/integrity-hub/
- Problematic Paper Screener: https://pps.irit.fr/

## Data repositories

### Biomedical / omics

- NCBI GEO / SRA
- ENA
- PRIDE / ProteomeXchange
- MassIVE
- PDB / EMDB
- ClinicalTrials.gov and other official trial registries

### General

- OSF
- Zenodo
- Dryad
- Figshare
- institutional repositories
- GitHub/GitLab or archival software releases

## Statistical methods

- GRIM: checks whether rounded means of integer-valued observations are mathematically possible for stated sample sizes.
  Brown & Heathers, 2017, DOI 10.1177/1948550616673876.
- GRIMMER/SPRITE: extensions/reconstruction methods; use as consistency screens, not fraud classifiers.
- statcheck: extracts common NHST reports and recomputes p-values. It has style/assumption limitations and can produce false positives around corrections/one-tailed tests.
  Nuijten et al., DOI 10.1002/jrsm.1408.

## Image tools/approaches

- Local transformed-duplicate scanning: bundled `scripts/image_similarity.py`.
- Commercial/editorial tools such as ImageTwin or Proofig may help when available.
- Automated duplicate/splice detectors should be followed by expert inspection and raw-image verification.
- Generative-AI images can lack classic duplication fingerprints; provenance and native acquisition files are more decisive.

Relevant research:
- Bik et al., inappropriate image duplication in biomedical papers, mBio 2016, DOI 10.1128/mBio.00809-16.
- AI-enabled image fraud in scientific publications, PMID 35845832.

## Citation verification

For scholarly references, search DOI/title in Crossref, publisher, PubMed/OpenAlex/Semantic Scholar as appropriate, then open the primary source for load-bearing claims.

For law, prefer official court dockets/opinions, statutes, regulations, and authoritative citators where available. Verify quoted text at the cited page.

## Current AI/paper-mill threat

- COPE/STM paper-mill report documents manufactured papers/authorship sale and multi-signal detection.
- Nature reported in 2024 that generative AI makes synthetic scientific images easier to create and harder to detect by classic duplication methods.
- Frontiers retracted a 2024 review article specifically after concerns about AI-generated figures.

Do not rely on generic “AI text detectors” as proof of misconduct; error rates and model drift make them unsuitable as a sole evidentiary basis.
