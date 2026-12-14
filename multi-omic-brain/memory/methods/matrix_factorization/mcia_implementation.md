---
name: mcia_implementation
description: MCIA in R — omicade4::mcia(df.list, cia.nf = 2, cia.scan = FALSE, nsc = TRUE, svd = TRUE): features × samples, non-negative shift, extract SynVar factors and block loadings, plot/selectVar; nipalsMCIA alternative
metadata:
  type: general-fact
---

Package: Bioconductor `omicade4` 1.54.0 (benchmark used 1.3; depends on `ade4`). Not installed locally; signatures checked from package source.

Steps:
1. Blocks: list of data.frames, matrices or ExpressionSets. Features × samples. All blocks same number of columns, same sample order. No column-name check, so verify `identical(colnames(...))` yourself ([[mofa_diablo_matrix_orientation]]).
2. QC: no NA or Inf (mcia stops). No feature constant at the table minimum (stops: 'There are features in data.frame …'). Impute/filter first ([[missing_data_method_choice]]).
3. Equalise block sizes: top-variance features per block ([[feature_scaling_and_block_size]]).
4. Non-negativity: the default `nsc = TRUE` calls `ade4::dudi.nsc`, which errors 'negative entries in table'. momix fix per block: `x <- x + abs(min(x))` if min < 0, then `x <- x / max(x)` → [0,1]. **Modifiable:** shift scheme. Not prescribed by omicade4; per-block shift preserves within-block relative structure.
5. Fit: `fit <- omicade4::mcia(df.list, cia.nf = 10)`. Defaults: `cia.nf = 2`, `cia.scan = FALSE` (ignored in code), `nsc = TRUE` (docs: 'highly recommended'), `svd = TRUE`. **Modifiable:** `cia.nf` (benchmark used 10 for TCGA; vignette kept 10 and read the scree plot); `nsc = FALSE` = CA on first table + row-weighted CA on the others.
6. Extract:
   - Factors (consensus) `fit$mcoa$SynVar`. Block-specific sample scores are in `fit$mcoa$Tl1` (ade4 mcoa convention; unverified slot for omicade4 output).
   - Feature loadings: `fit$mcoa$axis` stacked over blocks. momix took rows `1:nrow(block1)` for block 1. Use `fit$mcoa$Tco` / block index for others (unverified).
   - `fit$mcoa$RV` = pairwise RV between tables.
7. Inspect: `plot(fit, axes = 1:2, phenovec = group, sample.lab = FALSE, df.color = 1:k)` (4 panels: samples linked across tables, variables, scree, pseudo-eigenvalues). `selectVar(fit, a1.lim = c(2, Inf), a2.lim = c(-Inf, Inf))` selects features by coordinates. `plotVar(fit, var = c(...), var.lab = TRUE)`. The Rd example uses `df.col` but the documented arg is `df.color`.
8. Downstream: preranked GSEA on each loading column; associate factors with covariates/survival ([[jdr_factor_evaluation_protocol]]).

Alternative: Bioconductor `nipalsMCIA` 1.12.0, `nipals_multiblock(data_blocks_mae, col_preproc_method = "colprofile", block_preproc_method = "unit_var", num_PCs = 10, tol = 1e-9, max_iter = 1000, color_col = NULL, deflationMethod = "block", plots = "all", harmonize = TRUE)`. Takes a MultiAssayExperiment. Built-in block scaling options (`unit_var`, `num_cols`, `largest_sv`, `none`) address block-size imbalance. Returns global/block scores, loadings, eigvals. Not used in Cantini; scaling-option semantics per roxygen.

**Source:** Cantini2021-zy p.10, p.12; momix scripts/runfactorization.R; pkg docs omicade4 1.54.0 (bioc devel R/mcia.R, man/mcia.Rd, vignettes/omicade4.Rnw), ade4 (CRAN R/dudi.nsc.R), nipalsMCIA 1.12.0 (bioc devel R/nipals_multiblock.R) (verified 2026-12-11)
