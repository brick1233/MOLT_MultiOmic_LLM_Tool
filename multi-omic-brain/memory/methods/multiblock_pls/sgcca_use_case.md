---
name: sgcca_use_case
description: When to pick sGCCA/rGCCA — unsupervised N-integration of >2 omics on same samples, correlated cross-block feature networks without outcome; poor class discrimination → DIABLO if labels exist
metadata:
  type: stat-fact
---

- Question: which variables co-vary across >2 omics measured on same samples, no outcome? Unsupervised N-integration (mixOmics guide: "(sparse) Generalised CCA", >2 blocks, 1 study).
- One of most widely used CCA generalisations for multi-omics (Baiao2025-kl).
- Output: interconnected networks of correlated features (dense, few modules, high gene-set enrichment in Singh TCGA benchmark, [[diablo_benchmark_results]]), but poor discrimination of phenotype groups → use DIABLO when labels exist and panel must separate them ([[diablo_use_case]]).
- 2 blocks → CCA/rCCA ([[cca_use_case]]) or PLS ([[pls_use_case]]); continuous outcome with >2 blocks → block (s)PLS ([[mixomics_method_selection]]).
- sparse (sGCCA) when feature selection wanted; rGCCA when all features kept with shrinkage.
- Unsupervised jDR benchmark (Cantini 2021; RGCCA CRAN pkg, default params, 10 factors): top-3 for simulated clustering in 5/6 scenarios (Jaccard). Survival-associated factors in 7/10 TCGA cancers (best in breast, corrected p = 1e-3). Best overall for clinical-annotation association (top-3 in 6/10). In ovarian cancer no transcriptome factor of any method tracked survival, but one RGCCA miRNA-specific factor did → inspect every block's components, not just the transcriptome's. Authors: co-inertia (MCIA) enforces cross-omic relations more efficiently than correlation (RGCCA).

**Source:** Baiao2025-kl p.2; Singh2019-wx p.2, p.4-5; mixomics.org/getting-started/selecting-your-method/ (accessed 2026-12-10); Cantini2021-zy p.5-7, p.10
