---
name: limma_use_case
description: When to pick limma — per-omic univariate feature-wise linear models + empirical Bayes for DE/association under any design at small n; baseline/companion to integration, feature-level stats for footprint/COSMOS; not for prediction or cross-omic covariation
metadata:
  type: stat-fact
---

- Question: which features in ONE omic block differ by group / associate with covariate, adjusting for batch/confounders? Feature-wise linear model per row, information borrowed across features (p.2).
- Designs: 2+ groups, factorial, interactions, time course / regression splines, continuous covariates, batch adjustment, custom contrasts; even another gene's expression as covariate to test inter-gene dependence (p.2, p.7).
- Strongest where n small and design complex: EB variance moderation keeps inference stable with few replicates (p.3). Bulk cohorts of 100s still benefit from weights, blocking, trend modelling (inference).
- Platforms: microarrays, RNA-seq (via voom), high-throughput PCR, protein arrays; applied beyond expression to quantitative proteomics, NMR, PCR/Nanostring, DNA methylation arrays, comparative ChIP-seq (p.2, p.11). Same downstream pipeline for all after platform-specific preprocessing (p.2).
- Repeated measures / related samples (same subject, same collection time) → `duplicateCorrelation` blocking, not separate pairwise tests (p.2, p.8).
- Role in multi-omic pipelines: per-omic exploration/baseline before integration; moderated t of ALL features feeds footprint/COSMOS ([[footprint_activity_inference]], [[cosmos_implementation]]); supervised DE pre-filter for classifiers only inside CV folds ([[nested_cv_supervised_integration]], [[supervised_integration_preprocessing]]).
- Not for: multivariate prediction, cross-omic covariation/latent factors → [[diablo_use_case]], [[mofa_use_case]]; ignores feature–feature correlation in inference (inference).
- Comparing two contrasts (do two treatments affect same features?): Venn overlap of DE lists too crude (cut-off sensitive, low power, shared-control bias) → `genas` estimates biological correlation of logFCs without cut-off (p.9).
- Gene/pathway-level follow-up → [[limma_gene_set_testing]]. Model details → [[limma_framework]]; R steps → [[limma_implementation]].

**Source:** Ritchie2015-qv p.2-3, p.7-9, p.11
