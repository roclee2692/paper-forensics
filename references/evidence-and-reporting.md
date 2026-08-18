# Evidence and reporting rules

## Purpose

The audit should be skeptical without becoming defamatory. The central distinction is between an anomaly in the scholarly record and a conclusion about a person's intent.

## Evidence ladder

### Weak signals

Examples: awkward prose, long decimals, unusually strong effects, lack of code, a single duplicated-looking panel, non-replication by another group.

Action: generate hypotheses and targeted checks. Do not label fraud.

### Reproducible inconsistencies

Examples: arithmetic cannot be reproduced; a citation does not exist; `n` differs across files; the same image is used for different stated conditions; a “raw” table is a fixed mathematical transform of another condition with no disclosed processing.

Action: document exact locations, equations/hashes, and plausible benign explanations.

### Strong fabrication/falsification-compatible patterns

Require at least one of:

- independent-looking observations are deterministically generated from one another across many targets/replicates;
- raw/source data demonstrably cannot generate the reported figure;
- the same underlying artifact is transformed and relabeled as multiple experiments;
- sample/genotype/sequence identity directly contradicts the claimed origin;
- a central experiment is represented by synthetic/substituted data and provenance excludes a benign mix-up.

Action: use G3, state that intent is not established unless separate evidence supports it.

### Established misconduct

Use G4 only with institutional/regulatory findings, explicit retraction reason, admission, or direct evidence sufficient to establish fabrication/falsification under the relevant standard.

## False-positive controls

Before escalating a numerical anomaly, test:

- normalization against a shared denominator;
- percentages constructed by definition;
- shared negative/positive controls;
- technical replicates mistakenly read as biological replicates;
- instrument rounding/export formatting;
- formula cells converted to values for publication;
- imputation/interpolation described in methods;
- paired designs creating legitimate dependency;
- standard curves/calibration transformations.

Before escalating an image anomaly, test:

- legitimate reuse of a loading control with explicit disclosure;
- shared field of view used for different channels;
- montage or composite construction stated in legend;
- representative image reused in a review rather than as new experimental evidence;
- publisher production artifacts.

Before escalating a citation anomaly, distinguish:

- typo in volume/page/year;
- early-online vs final metadata;
- translated titles;
- preprint vs journal version;
- truly nonexistent source or unsupported quotation.

## Intent

Research-misconduct standards generally distinguish honest error from knowing, intentional, or reckless fabrication/falsification/plagiarism. A forensic audit usually cannot infer mental state from a PDF alone.

Use precise language:

- “The reported values are mathematically inconsistent.”
- “These columns are deterministic transforms of one another to within 2e-7 relative residual.”
- “The same image content appears under two stated conditions after horizontal reflection.”
- “This is compatible with copy/paste, relabeling, or a derived-data pipeline; the paper does not explain which.”
- “Intent cannot be determined from the public record.”

Avoid:

- “The author obviously fabricated this.”
- “This proves the whole lab is fraudulent.”
- guilt by coauthorship or association.

## Multiple-comparison discipline

A large forensic sweep will create accidental anomalies. Record how many comparisons/tests were made. Prioritize patterns that are:

1. repeated;
2. exact or near-exact beyond plausible measurement precision;
3. central to a claim;
4. independently verifiable;
5. difficult to explain by the stated pipeline.

Use simulations or null models when interpreting rare patterns. Report effect sizes/residuals, not only p-values.

## Risk labels

- Low: no material signal in checks performed; provenance reasonably complete.
- Moderate: G1/G2 issues or substantial missing reproducibility artifacts.
- High: one or more G3 patterns affecting important evidence.
- Critical: G4 finding, or several independent high-confidence G3 findings affecting central claims.

Risk is not the probability that the authors committed fraud.
