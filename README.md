# EZH2 in breast invasive carcinoma — exploratory bioinformatics project

**Abhijeet Mishra | Third-year Biotechnology student, KIIT University | December 2026**

## Research question
Is EZH2 dysregulated in breast invasive carcinoma, and are expression or genomic alterations associated with clinical features?

## Main findings
- TCGA-BRCA EZH2 mRNA higher in tumours (114 normal, 1,097 tumour; portal p=1.11e-16).
- TNBC highest median among displayed major subclasses; HER2+ versus TNBC not significant.
- Survival p=0.72 (not significant).
- 15/996 samples altered (7 amplifications, 5 deep deletions, 3 mutations).
- STRING: 11 nodes, 42 edges, 170 enriched terms; PRC2/chromatin regulation.
- GEPIA3 supports mRNA pattern; EED not significant; LUAD higher tumour expression; CPTAC protein abundance lower in tumour.

### Tumour vs Normal Expression

![Expression](./Fig01_BRCA_expression_display.png)

### Kaplan–Meier Survival Analysis

![Survival](./Fig03_survival_display.png)

### Genomic Alterations

![Genomic alterations](./Fig04_alterations.png)

### STRING Protein Association Network

![STRING](./Fig05_STRING_display.png)

## Reproducibility
`data/` contains uploaded exports and derived result tables; `evidence/` contains source screenshots; `figures/` contains original and white-background / contrast-adjusted display versions. `manifest.csv` maps original names to copies and SHA256 hashes. `docs/` contains the report and portfolio materials. `AUDIT.md` records checks and limitations.

Run `python code/verify.py` from the repository root (Python 3; standard library and networkx). Portal statistical outputs are not recalculated without the underlying data. Report references provide DOI and database URLs. Research papers are not redistributed.

## Scope
This exploratory bioinformatics project
investigates the expression and clinical
relevance of EZH2 in breast cancer using
publicly available datasets. The findings
require further experimental and clinical
validation.

GEPIA3 and UALCAN share TCGA data, while
RNA and protein analyses use different cohorts.

AI tools assisted with documentation and
numerical verification.
