---
name: feature_scaling_and_block_size
description: Cross-method scaling facts — per-feature z-score equalizes features not blocks; large blocks dominate variance; package centering/scaling defaults differ (pointers to package atoms); impute-before-z-score order caveat; benchmark filter recipes
metadata:
  type: stat-fact
---

- Per-feature z-scoring (mean 0, SD 1) puts layers on comparable scales (Anagho-Mattanovich2026-ju) but equalises feature variance, not block size: blocks with many more features can still dominate MOFA total variance (Anagho protocol doesn't address).
- Block sizes can differ by orders of magnitude even after top-variance filtering (RV144 example → [[supervised_integration_preprocessing]]).
- Mitigations seen: top-N most variable features per block (sizes differ by source: Anagho → [[mofa_implementation]], Novoloaca → [[supervised_integration_preprocessing]]); MOFA guidance = similar feature counts across views ([[mofa_implementation]]); DIABLO keepX per block caps selection per block ([[diablo_implementation]]).
- Distance-based methods (SNF Euclidean) are scale-sensitive → scale before ([[preprocessing_requirements_by_family]]).
- Package centering/scaling defaults differ, even within one package → check per function before relying on pre-scaled input: mixOmics per-function defaults (PLS family scale on, `pca()` off, `rcc()` none) → [[mixomics_data_input_requirements]]; `PMA::CCA` standardizes by default → [[cca_implementation]].
- Order caveat (inference, not stated in sources): impute before z-scoring, or z-score on observed values only, so imputed values don't distort mean/SD.
- Feature-count imbalance is general, not MOFA-specific: early integration (concatenation) gives omics with more features more weight unless normalised, ignores per-omic distributions, inflates dimension (Rappoport); jDR output weighted toward omics with more features (TCGA ~800 miRNA vs 5000 CpG vs 20,000 genes; Cantini). Fixes: per-omic normalisation + per-omic feature selection to comparable counts (equal prior opportunity per omic), or regularisation (LASSO as in iCluster, nuclear norm as in LRAcluster).
- Benchmark recipes from repo code. **Modifiable:** top-N per omic, which methods get filter.
  - Rappoport (Shamir-Lab benchmark.R): drop zero-variance features; log(1+x) for RNA-seq + miRNA-seq only (not methylation); top 2000 variance features per omic only for k-means, spectral, MCCA, NMF; per-feature z-score for all except iCluster, PINS, LRAcluster, NMF.
  - Cantini momix (scripts/runfactorization.R): rank features by SD, keep top 5000 per omic (filtering = "stringent") or 6000 (other non-"none" setting).
- Block modularity metric (Ghaemi2019-nb): number of PCs needed for 90% variance per block (fewer PCs = more inter-correlated features). Not correlated with #features across 7 blocks. Observation (one study, n=17 subjects): blocks w/ more independent features predicted better regardless of size. Block size + modularity imbalance = stated reason to integrate late (stacking) rather than concatenate ([[stacked_generalization_use_case]]).
- Supervised sparse models on concatenated blocks (naive Lasso, CoxBoost, glmboost) discount low-dimensional blocks: in Herrmann TCGA survival benchmark they selected 0 clinical variables and ≤1 miRNA feature (miRNA block 593–1002 features, Table 2 p.6 vs much larger cnv/rna blocks). Group-structure-aware methods (blockForest, IPF-Lasso, priority-Lasso, GRridge) generally include variables from both low-dim groups; clinical-favoring CoxBoost selected no miRNA → [[blockforest_use_case]].

**Source:** Anagho-Mattanovich2026-ju p.6, p.8; Novoloaca2024-mq p.4-5; Baiao2025-kl p.3; mixOmics GitHub source (dev v6.39.0; defaults re-verified on installed 6.34.0 → [[mixomics_data_input_requirements]]), PMA 1.2-4 source (pkg docs, verified 2026-12-10); Rappoport2018-mj p.2; Cantini2021-zy p.4; repo github.com/Shamir-Lab/Multi-Omics-Cancer-Benchmark benchmark.R, momix scripts/runfactorization.R (verified 2026-12-11); Ghaemi2019-nb p.4, p.6; Herrmann2021-pt p.7-8 (Table 4)
