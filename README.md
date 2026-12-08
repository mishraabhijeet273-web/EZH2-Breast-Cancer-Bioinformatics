<img width="941" height="495" alt="image" src="https://github.com/user-attachments/assets/40a0e427-7add-4d07-a74a-b3462ff1b5ec" /># EZH2 in breast invasive carcinoma — exploratory bioinformatics project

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
Original data exports, statistical results, research figures and supporting evidence are included in this repository. The research report provides detailed methodology, results and scientific references.
The Python verification script supports numerical checks of genomic alterations and protein association data. Portal-reported statistical results were not independently recalculated.

## Scope and Limitations
This exploratory study investigates the expression and clinical relevance of EZH2 in breast cancer using publicly available datasets. GEPIA3 and UALCAN share TCGA data, while RNA and protein analyses use different cohorts. Further experimental and clinical validation is required.

## Contribution
I performed database analyses, collected research evidence and generated visualizations using UALCAN, cBioPortal, STRING and GEPIA3. AI tools supported data organization, analysis scripting, numerical verification and scientific documentation.
