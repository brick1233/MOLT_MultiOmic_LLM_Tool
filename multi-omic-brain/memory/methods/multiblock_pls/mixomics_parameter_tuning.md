---
name: mixomics_parameter_tuning
description: mixOmics tune() family — CV choice of ncomp, dist, keepX/keepY, rCCA lambdas; full list of exported tune.* functions incl. tune.block.splsda, tune.mint.splsda; default dist max.dist; grid vs compute trade-off; no outer hold-out
metadata:
  type: stat-fact
---

- Generic `tune()` + exported (verified installed 6.34.0): `tune.pca`, `tune.spca`, `tune.pls`, `tune.spls`, `tune.plsda`, `tune.splsda`, `tune.rcc`, `tune.block.plsda`, `tune.block.splsda`, `tune.mint.plsda`, `tune.mint.splsda`, `tune.splslevel`.
- Cross-validation selects: `ncomp`, distance `dist` (classification; default "max.dist" in tune.splsda / tune.block.splsda → pass explicitly if other wanted), variables retained `keepX` / `keepY` (sparse models; `test.keepX`, `test.keepY` grids). Unsupervised special cases: tune.pca (ncomp), tune.rcc (ridge regularisation, [[cca_implementation]]).
- Trade-off: grid size vs computation time.
- Tuning CV runs only within data supplied → tuning + assessment on same data inflates performance; nest tuning inside outer CV ([[nested_cv_supervised_integration]]). Method-specific settings: [[diablo_implementation]], [[plsda_implementation]], [[pls_implementation]].
- Example data `liver.toxicity`, `breast.tumors`, `nutrimouse`.
- ncomp rule: one-sided t-tests check whether each added component lowers CV error (overall or BER). Default `signif.threshold = 0.01` in tune.* and perf. If nrepeat < 3 or `validation = "loo"`, the t-test is skipped: perf warns and `$choice.ncomp` = min-error component; `tune.splsda` returned `$choice.ncomp$ncomp = NULL` at nrepeat = 2 (observed 6.34.0). → use nrepeat ≥ 3. Heuristic: K−1 components usually enough for K classes. Check by fitting non-sparse model with K to K+2 components first. **Modifiable:** signif.threshold, measure ("BER" | "overall").
- keepX = soft-thresholding: replaces the L1 lambda with the number of features kept per component, unlike glmnet / PMA. Tuned one component at a time (comp 1 → H), same grid every component; N-integration allows a different grid per block, but every cross-block combination is tested → compute grows fast. Tie → smallest keepX returned (minimal signature). Grid design: (1) bounds from follow-up use (wet-lab validation → small; GO enrichment → large); (2) compute. Single-omics + MINT: coarse grid first, then finer grid inside its bounds. Coarse-first impractical for N-integration. **Modifiable:** test.keepX grid.
- Parallel: the paper's `cpus` argument is replaced by `BPPARAM = SerialParam()` (BiocParallel) in tune.splsda, tune.block.splsda, perf.mixo_plsda/splsda, perf.sgccda; tune.mint.splsda / perf.mint.splsda take neither. Also `seed = NULL` arg for reproducible CV. → pass e.g. `BPPARAM = BiocParallel::MulticoreParam(workers = 4)` (worker count = user choice).
- Compute reference (2013 MacBook Pro, 16 GB; Table 2): sPLS-DA srbct 63×2308: tune 5-fold×10, 6 comps, grid 39, 1 cpu → 9 min; perf (3 comps) 31 s. DIABLO breast.tcga 150×(200;184;142), 2 comps: tune 10-fold×1, grid 13/block, 2 cpus → 18 min; perf 10-fold×10, 1 cpu → 25 s. MINT stemcells 125×400, LOGOCV, 2 comps, grid 100 → tune 30 s, perf 0.2 s. Large N-integration tuning → cluster; final models are fast.

**Source:** mixomics.org/parameter-tuning/ (accessed 2026-12-10); Novoloaca2024-mq p.5-6; Rohart2017-eg p.7-9 (Table 2 p.9); pkg source github.com/mixOmicsTeam/mixOmics NAMESPACE, R/tune.splsda.R, R/tune.block.splsda.R (verified 2026-12-10); pkg docs mixOmics 6.34.0 (installed, verified 2026-12-11)
