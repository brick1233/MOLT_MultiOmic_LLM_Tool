---
name: jdr_benchmark_verdict
description: Cantini 2021 benchmark of 9 unsupervised joint dim. reduction methods (iCluster, intNMF, JIVE, MCIA, MOFA, MSFA, RGCCA, scikit-fusion, tICA) on InterSIM simulation, 10 TCGA cancers, single-cell — which method per question
metadata:
  type: stat-fact
---

Design (Cantini2021-zy):
- 9 jDR methods, chosen to span the main formulations, handle >2 omics, and be implemented in R/Python with documented software.
- Default parameters throughout. Same k imposed on all methods. Only samples profiled in all omics.
- Three sub-benchmarks:
  1. InterSIM simulation: 5/10/15 clusters, equal or random sizes, n = 100 ([[intersim_multiomic_simulation]]).
  2. TCGA, 10 cancers: mRNA + methylation + miRNA, n = 170 (AML) to 621 (breast), k = 10 factors.
  3. scRNA + scATAC on 206 cells from 3 cell lines.
- Protocol → [[jdr_factor_evaluation_protocol]].

Results by question:
- Recover sample clusters (simulated): all methods JI ≥ 0.6, ARI ≥ 0.6. Best: intNMF (JI ~1, ARI 0.9–1), then iCluster (variable at 5 and 10 clusters). Best non-clustering methods: MCIA, MOFA, RGCCA (top-3 JI in 6/6, 6/6, 5/6 scenarios). Weakest: tICA, scikit-fusion.
- Breast cancer vs ER/PR/HER2 and COCA subtypes (k = 4): mostly low agreement (JI 0.2–0.6, ARI 0.2–0.5). JIVE best (JI = ARI = 0.4); MCIA best ARI (0.5). Neither reference is ground truth.
- Survival (Cox, Bonferroni): the number of survival factors depends more on cancer type than on method. None found in colon, lung or ovarian. MCIA, RGCCA, JIVE best (7/10 cancers each). These also beat DR on transcriptome alone (supp).
- Clinical annotations (age, days to new tumour, gender, neoadjuvant therapy): top-3 = RGCCA 6/10, MCIA 5/10, MOFA 5/10. intNMF, scikit-fusion, tICA weakest (2/10). Mean selectivity 0.49.
- Metagene pathway enrichment (fgsea; Reactome / GO / Hallmarks): tICA and MCIA best on average. Mean selectivity 0.30 / 0.35 / 0.26.
- Single-cell (cell line from factors 1–2, C-index, 0 = best): tICA = MSFA 0, MCIA 0.018, intNMF 0.025, RGCCA 0.077, MOFA 0.12, scikit-fusion 0.19, JIVE 0.23, iCluster 0.25. jDR ≥ Seurat and LIGER on clustering.
- MSFA did not converge on TCGA → excluded there.

Recommendations (authors):
- Clustering → intNMF. Factor-level clinical/survival → MCIA, JIVE, MOFA, RGCCA. Metagene biology/pathways → tICA, MCIA.
- Several or open questions → MCIA, the most consistent across all sub-benchmarks ([[mcia_use_case]]).
- Omics-specific-factor methods (MCIA, RGCCA) often beat shared/mixed ones. Hypothesis: they capture complementary as well as shared signal.

Limits (for transfer to ~100s-sample clinical cohorts):
- Continuous data only (expression, methylation); no discrete omics (CNV, mutation). Only MOFA and scikit-fusion had prior discrete-data use.
- Fixed k for all methods, not each method's optimal k.
- Missing samples not tested. Many best methods need complete matched samples ([[missing_data_method_choice]]).
- Only the transcriptome factor was evaluated for omics-specific methods → underestimates them.
- Mostly linear methods. No proteomics/metabolomics blocks tested in bulk (simulation used methylation/mRNA/protein).

**Source:** Cantini2021-zy p.4-10
