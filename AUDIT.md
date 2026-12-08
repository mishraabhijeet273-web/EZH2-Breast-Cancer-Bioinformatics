# Evidence audit — 8 December 2026

- **1**: PubMed search shown — Screenshot of literature search
- **2**: Review downloaded; personal reading not independently verifiable — Chen 2024
- **3**: Biology summarized; student should review — Background
- **4**: Reviewed human Q15910 available — UniProt text
- **5**: 150–250 word background drafted — Report p1
- **6–9**: TCGA BRCA, EZH2, normal vs tumour confirmed — Fig01
- **10**: Counts, direction, reported p and session date recorded — Research log
- **11**: Plot saved — Fig01
- **Step 3**: Molecular subtype analysis and interpretation — Fig02; 6 p-values
- **12–16**: Survival groups, p=0.72, plot, interpretation retained — Fig03
- **17–20**: Study, EZH2 and OncoPrint verified — OncoPrint; raw files
- **21**: 15/996; alteration types recomputed — Fig04; data
- **22**: Exploratory clinical subgroup analysis; limited n — Clinical screenshots
- **23–25**: Human EZH2; 11 nodes; neighbours and settings — STRING edges/settings
- **26–27**: 170 terms; five chosen with FDR and IDs — Enrichment TSV
- **28**: Literature integration drafted — Discussion
- **Step 7**: All seven synthesis questions addressed — Discussion / conclusion
- **Page 5**: LUAD, EED, GEPIA3, CPTAC; spreadsheet; poster/slides — Supplementary figures and outputs

## Verified computational checks
- 996 unique sample IDs per genomic table; 15 altered, 981 unaltered; no overlap; genomic calls reproduce the binary matrix.
- 42 unique edges, 11 nodes, mean degree 7.6364, mean clustering 0.8674603; minimum score 0.793.
- 170 unique enrichment category/term pairs; all five individual tables exactly match combined export; all FDR ≤ 0.05 (one term at reported 0.0500; 169 strictly below).

## Remaining limitations / review before submission
- Survival endpoint, grouping cutpoint and test not independently verified from the supplied figure; p-value reported as portal output.
- GEPIA3 boxplot test implementation and adjusted q-value not present in export; do not claim q=0.01 is the observed q.
- Full clinical statistics and original mutation-table exports not available as separate files; screenshots and raw mutation matrix retained.
- No independent recalculation of RNA, protein, survival or STRING enrichment p-values (underlying sample-level inputs unavailable).
- Dates from workflow screenshots/conversation; student to confirm exact dates if necessary.
- Personal reading and understanding of papers cannot be independently certified.
- GEPIA3 substituted for GEPIA2; shared TCGA data means cross-platform corroboration, not independent validation.
- Literature PDF 04 is Gallardo et al., not Kaplan–Meier. The actual survival PNG is present.
- No further database analysis required to meet the guide’s core scope.
