---
name: preprocessing_requirements_by_family
description: Data-shape/distribution demands per method family — matched samples, p>>n, non-negativity for NMF/MCIA, Gaussian for iCluster, scale-sensitive SNF distances, count likelihoods for VAEs, tensor identical-features demand, batch handling
metadata:
  type: stat-fact
---

Baiao2025-kl gives no explicit normalization/filtering recipes; demands implied by models:
- CCA/PLS/JIVE/iCluster: same sample set across blocks ([[multiomics_input_requirements]]). p ≫ n CCA failure + fixes → [[cca_framework]].
- NMF family (jNMF, intNMF, iNMF/LIGER, UINMF): constraint F, W ≥ 0 → data must be non-negative (counts, shifted/rescaled values); z-scored data invalid without shift.
- MCIA (omicade4 default `nsc = TRUE`): errors on negative entries → shift/rescale recipe → [[mcia_implementation]].
- iCluster: Gaussian errors/latent → continuous, roughly normal data; iClusterPlus/LRAcluster for discrete/categorical. MOFA: multiple likelihoods + missing values natively ([[mofa_framework]]).
- SNF: Euclidean distance on features → scale-sensitive ([[feature_scaling_and_block_size]]); doesn't distinguish data types ([[snf_framework]]).
- VAEs: Gaussian likelihood default; single-cell counts → negative binomial noise models (scVI/totalVI/MultiVI style). MIDAS pads missing features with zeros + masks them in decoder.
- mixOmics PLS family: continuous, platform-normalized data; no distributional assumption ([[diablo_implementation]]).
- Batch effects → [[batch_and_confounder_adjustment]].
- Dimension-reduction family generally assumes real-valued data; applying to binary/count technically possible but often inappropriate (Rappoport) → mixed types: similarity-based methods (only need a per-omic similarity measure; categorical/ordinal OK) or iClusterPlus/LRAcluster likelihoods (numeric, count, binary).
- Tensor methods (tICA): need identical samples AND features in every omic. Workaround: per-omic sample × sample correlation-of-correlation matrix (loses information).
- Most jDR methods need matched samples. MOFA and scikit-fusion tolerate partially shared samples; Cantini also lists JIVE, but r.jive code completes NAs by iterative SVD and whole-NA sample columns are untested → [[jive_framework]].

**Source:** Baiao2025-kl p.2-5, p.8, p.10-11; Rappoport2018-mj p.2, p.5-6, p.9; Cantini2021-zy p.4, p.10; momix scripts/runfactorization.R; pkg docs ade4 (CRAN source R/dudi.nsc.R, verified 2026-12-11)