# The Computational Value of Structural Information in Constraint Search

**Research Paper No. 001 · IRL-PUBLIC-001**  
Alexander Naudé · Independent Research Laboratory, Ireland  
Version 1.0 · Study completed 24 December 2026 · Not peer reviewed

> Version 1.0 prepared for authorised public release. Licences described in the [licence allocation](LICENSING.md) take effect only upon authorised public release of these materials by the rights holder. Fresh independent implementation reproduction is deferred, not waived.

[Read the paper (PDF)](paper/Research-Paper-001-v1.0.pdf) · [Scientific protocol](protocol/frozen-scientific-protocol.md) · [Reproduction guide](reproduction/README.md) · [Results data dictionary](results/README.md)

## Research question
Does repeatedly obtaining structural information during a constraint search justify its computational cost? Three established variable-ordering rules were compared in otherwise identical exact three-colourability search: A (ascending label), B (static descending original degree, then label), C (dynamic minimum legal colours, then label).

## Results

All 108 method–instance decisions matched the separately authored exhaustive correctness oracle, and 88 SAT witnesses (22 oracle + 66 candidate) and 144 counter rows were independently validated. The predeclared hypothesis was **not supported**: C/A median paired node-count reduction was 0% (required ≥20%); strict wins 15/36 (required ≥22/36). The secondary pooled A-to-C node reduction of 76.21% is not the typical paired improvement.

| Recorded work | A | B | C |
|---|---:|---:|---:|
| Search nodes | 3,068 | 662 | 730 |
| Inclusive adjacency inspections | 21,256 | 4,780 | 35,356 |
| Inclusive assigned-colour comparisons | 15,863 | 2,833 | 12,995 |

![Paired node reductions](figures/01-paired-node-reductions.png)

![Aggregate measured work](figures/02-aggregate-effort.png)

The aggregate visualisation uses separate scales; inspection and comparison totals include branch and heuristic operations of the corresponding type, not every computational operation. Static degree preprocessing and selector counts are reported separately.

![Structure sensitivity](figures/03-structure-sensitivity.png)

The corpus comprises 36 synthetic labelled graphs of 6–10 vertices, six families and three dependent relabelling pairs. It is not representative of a general graph population. Timings are observed single-run descriptive measurements, not hard guarantees. The study does not claim novelty, universal superiority, inferential significance, or a complexity result.

## Contents
- **paper/**: version 1.0 manuscript (PDF and editable DOCX), a separately identified editorial derivative from the accepted study manuscript; no numerical or scientific revisions.
- **protocol/**: public-safe frozen scientific methodology excerpt and actual execution qualification, not an export of internal governance.
- **src/**: byte-exact original pure Python candidate solver and exhaustive oracle.
- **datasets/**: byte-exact eight development and 36 evaluation graphs, source mapping, balanced method schedule and original manifest.
- **results/**: byte-exact original development and final ledgers, metadata, raw manifests, complete slot CSV, final analysis, all 72 adverse comparison rows.
- **figures/**: three accepted evidence-derived illustrations.
- **reproduction/** and **verification/**: reproduction instructions, historic source extracts and read-only verification receipt. Historical final harnesses/verification source are redacted text references, not executable or equivalent qualified rerun scripts.
- **CITATION.cff**: citation metadata identifying the intended repository and version; no unverified DOI or publication date is claimed.
- **LICENSING.md**, **LICENSE-MAP.csv** and **LICENSES/**: asset-specific licensing terms and third-party exclusions, effective on authorised public release.
- **SHA256SUMS.txt**: exact version member fingerprints.

## Independence and attribution
AI assistance contributed to literature review, scientific protocol, source authoring, engineering coordination, independent-design verification, analysis, and drafting. Alexander Naudé directed and reviewed the work. Independent evidence verification was completed, under a documented bounded operational independence exception; full provider traces and native hard resource/termination controls were not established. Independent fresh implementation reproduction remains deferred. No external human peer review, sponsorship, accreditation, or endorsement is claimed.

This package records the existing experiment. No new experimental execution or independently reproduced campaign is claimed. Consult the release repository and archive record for verified publication details. See the manuscript for references and limitations.
