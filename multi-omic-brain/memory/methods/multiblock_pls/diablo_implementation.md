---
name: diablo_implementation
description: DIABLO in mixOmics step by step — input layout, preprocessing, sample size, design, ncomp via block.plsda+perf, keepX via tune.block.splsda, final block.splsda, perf/auroc, nested-CV warning; settings from Singh, Anagho protocol, Novoloaca benchmark
metadata:
  type: general-fact
---

Package: R/Bioconductor mixOmics, `BiocManager::install("mixOmics")`. Versions used: v6.3.0 (Singh2019-wx tuning), 6.16.3 (Novoloaca2024-mq); calls below verified on installed 6.34.0 (formals + breast.TCGA run, 2026-12-11). Protocol timing ~2–4 h (Anagho-Mattanovich2026-ju). Singh paper names only mixOmics + "tune function"; exact calls from authors' Bioconductor vignette (mixOmics docs).

Input + preprocessing:
- `X` = named list of blocks, samples rows × features columns, SAME samples matched by row across blocks; orientation opposite to MOFA → [[mofa_diablo_matrix_orientation]]. `Y` = factor; dummy-coded internally (message "Design matrix has changed to include Y" = expected).
- No distributional assumption, but each block normalized for its platform beforehand; continuous-scale data.
- Centering/scaling internal (`scale = TRUE` default) → [[mixomics_data_input_requirements]].
- Needs complete matrices or imputation → [[diablo_missing_data_imputation]].
- Batch effects/confounders affect DIABLO: per-omics PCA first ([[pca_use_case]]); ComBat / confounder regression → [[batch_and_confounder_adjustment]].
- Very large blocks: pre-filter to cut compute. Singh mentions >50 000 features/block; Rohart2017-eg sets target <10K predictors/block (MAD, low-count, near-zero-variance filters) → [[mixomics_data_input_requirements]]. Novoloaca benchmark preprocessing (top-variance filter, complete-case, balanced folds) → [[supervised_integration_preprocessing]].
- Sample size: min 3, ideally 5+ replicates per condition; fewer → overfitting. Needs more samples per group than MOFA for robust training + reliable CV (Anagho).
- Singh case-study preprocessing examples: RNA-seq counts → logCPM log2((counts+0.5)/(lib.size+1)*1e6) as limma-voom; drop genes with counts<0 in >70% samples (as printed); miRNA same; microarray RMA; PAM50 genes removed from mRNA to avoid circularity with PAM50 outcome labels; transcripts with same gene symbol averaged.

Ordered steps:
1. Design (choice → [[diablo_design_matrix]]):
   `design <- matrix(0.1, ncol = length(X), nrow = length(X), dimnames = list(names(X), names(X))); diag(design) <- 0`
2. ncomp: `fit <- block.plsda(X, Y, ncomp = 5, design = design)`; `pf <- perf(fit, validation = 'Mfold', folds = 10, nrepeat = 10)`; `plot(pf)`; `ncomp <- pf$choice.ncomp$WeightedVote["Overall.BER", "centroids.dist"]` (rows "Overall.ER", "Overall.BER"; columns max/centroids/mahalanobis.dist; also `$MajorityVote`, `$AveragedPredict`, `$WeightedPredict`). `perf.sgccda` defaults `folds = 10, nrepeat = 1` → nrepeat >= 3 needed for the t-test choice ([[mixomics_parameter_tuning]]).
   - Guidance: G-1 components often suffice for G classes (Lê Cao 2011; as in LDA) — Novoloaca used ncomp = K-1 (=1 for binary); confirm via CV error per component + sample plots. Anagho: pick by lowest error rate + variance explained, typically 2–3.
3. keepX: `tune.block.splsda(X, Y, ncomp, test.keepX = list(block1 = grid, ...), design = design, validation = 'Mfold', folds = 10, nrepeat = 1, dist = "centroids.dist", seed = 42)` → `$choice.keepX`. Defaults (6.34.0): `ncomp = 2`, `nrepeat = 1`, `measure = "BER"`, `weighted = TRUE`, `signif.threshold = 0.01`, `BPPARAM = SerialParam()`, `seed = NULL`.
   - Default `dist = "max.dist"` → pass distance explicitly ([[mixomics_parameter_tuning]]). Without `test.keepX` → mixOmics default grid (Anagho protocol call: `tune.block.splsda(X = X, Y = Y, ncomp = 5, design = design, validation = 'Mfold', folds = 3, nrepeat = 10)`). Also exported: `tune.block.plsda()`, `tune(method = "block.splsda")`.
   - nrepeat: raise to 10-50 or more for thorough tuning (mixOmics docs, verified); parallel via `BPPARAM` ([[mixomics_parameter_tuning]]).
   - Grid: small values (<50, steps 5 or 10) suffice; little classification change across grids (Singh). Fine grid at start, coarse later; start ~5 to avoid panel too small to interpret (mixOmics docs). Typical 10–50 features/component (Anagho). Complex problems may need iterative grid refinement.
   - Panel size follows downstream use: gene-set enrichment needs larger panel than literature-search interpretation (Singh); select more variables than needed for prediction when enrichment planned (Novoloaca).
   - Grids in papers: Singh benchmark keepX [2,5,10,15,20]/block, ncomp=3, 5×5-fold CV; Singh breast cancer [5,10,15,20]/block × 4 blocks × 3 comps, centroids distance.
4. Final: `block.splsda(X, Y, ncomp = ncomp, keepX = keepX, design = design)`; `selectVar(model, block = , comp = )`. Protocol example: `block.splsda(X = X, Y = Y, ncomp = 2, keepX = list(Transcriptomics = 10, Proteomics = 10, Metabolomics = 10), design = design)`.
5. Plots + interpretation → [[diablo_result_interpretation]].
6. Assess: `perf(model, validation = 'Mfold', folds = 10, nrepeat = 10, dist = 'centroids.dist')` → `$MajorityVote.error.rate`, `$WeightedVote.error.rate`; `auroc(model, roc.block = , roc.comp = )`. `perf.assess()` alternative → [[mixomics_performance_assessment]].
7. New samples: `predict()` → [[diablo_prediction]].

Validation hygiene:
- WARNING: built-in `tune.block.splsda` / `perf` have no outer hold-out → tuning + assessing on same data inflates performance; tune keepX/ncomp only inside training folds of outer CV → [[nested_cv_supervised_integration]]. Novoloaca tuned keepX by minimizing CV error inside nested CV, `dist = "mahalanobis.dist"`, weighted majority vote, null design.
- Tune distance + ncomp on training only; independent test set used once (Singh/vignette). Design fixed between tuning and final model (mixOmics docs; → [[diablo_design_matrix]]). Protocol Problem 2 advice to re-tune design (0.5/0.7/0.05) = biased selection the vignette warns about unless inside outer CV (inference).

User decision points (ask before implementing; user ruling 2026-12-12):
- **Ask user: outer/nested CV?** Required for publication-ready performance. Optional for quick EDA or small n → skip, label error rates exploratory/optimistic.
- **Ask user: what comes next?** Downstream use sets panel size + whether DIABLO feeds it: enrichment → larger keepX or rank all features by loading (prerank, [[factor_component_pathway_enrichment]]); prediction/biomarker panel → small keepX; user may choose non-DIABLO enrichment.
- **Ask user: design weight, explain tradeoff** ([[diablo_design_matrix]]): cross-omic connections → 0.5–1; discrimination/prediction → 0–0.1. Fixed once chosen.
- ncomp: K classes → K−1 comps usually classify; report BER at that comp, extra comps for plots only.
- Duplicate measurements (same compound in 2 blocks/panels) → keep one copy; duplicates inflate between-block correlation → [[cross_block_duplicate_features]].
- Vote: even no. of blocks → MajorityVote 2–2 ties count as errors (ties NA, [[diablo_prediction]]); quote WeightedVote.

**Source:** Singh2019-wx p.1, p.3, p.7; supp p.5-7, p.10, p.24; Anagho-Mattanovich2026-ju p.7–8, p.10; Novoloaca2024-mq p.3, p.5-6; Rohart2017-eg p.4; (mixOmics docs) mixOmics Bioconductor vignette (github mixOmicsTeam/mixOmics vignettes/vignette.Rmd); mixomics.org/mixdiablo/ (accessed 2026-12-10); pkg docs mixOmics 6.34.0 (installed; formals + breast.TCGA run, verified 2026-12-11)
