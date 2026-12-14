---
name: diablo_missing_data_imputation
description: Making blocks DIABLO-ready under missingness — feature-before-sample filtering (>50%), KNN imputation (impute::impute.knn), mask-and-impute CV check, half-minimum for left-censored values; MOFA-vs-DIABLO thresholds in missing_data_method_choice
metadata:
  type: stat-fact
---

Protocol troubleshooting Problem 4 (high missing rates block DIABLO, steps 13–14):
1. Filter features first (>50% missing removed), then samples — reduces overall missingness while keeping samples.
2. Impute remainder with k-nearest neighbors; preserves local structure better than mean imputation. Tools: R `impute` package; Python scikit-learn. R call (impute 1.84.0 installed, verified 2026-12-11): `impute::impute.knn(data, k = 10, rowmax = 0.5, colmax = 0.8, maxp = 1500, rng.seed = 362436069)` → list, imputed matrix in `$data`. `data` = features × samples (genes in rows) → transpose mixOmics blocks ([[mofa_diablo_matrix_orientation]]). Rows with > rowmax missing are mean-imputed, not KNN. **Modifiable:** k.
3. Validate imputation by CV: mask known values, impute, compute error. High error → unreliable → MOFA. Benchmark requirements → [[imputation_benchmark_design]].
4. Per-layer <20% / >30% MOFA-vs-DIABLO thresholds → [[missing_data_method_choice]].
5. MNAR (e.g. metabolites below detection limit): censored-data approach, not standard imputation; left-censored values → half of minimum detected value. Hybrid MAR/MNAR R recipe → [[omics_missing_value_imputation_implementation]].
- Impute/z-score order caveat → [[feature_scaling_and_block_size]].
- mixOmics alternative: `impute.nipals()` → [[mixomics_missing_values_nipals]] (fetched page lists NIPALS NA-tolerance only for (s)PCA, (s)PLS, (s)PLS-DA; NA handling in block.splsda not stated).
- Single-digit LOD/RTI replacement gives poor classification accuracy at peptide/protein level (Song) → avoid when imputed values feed a classifier such as DIABLO (inference). Method taxonomy + LC-MS missing rates → [[single_omics_imputation_strategies]].

**Source:** Anagho-Mattanovich2026-ju p.11; mixomics.org/methods/missing-values/ (accessed 2026-12-10); Song2020-wr p.5-6 (Table 4); pkg docs impute 1.84.0 (installed, formals verified 2026-12-11)
