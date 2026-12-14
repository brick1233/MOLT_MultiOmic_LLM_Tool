---
name: blockforest_implementation
description: BlockForest setup — R blockForest (CRAN 0.2.7; Novoloaca 0.2.6, Hornung 0.2.0); blockfor() OOB random search over block weights; inspect fit$paramvalues (near-uniform = signal not found); predict on fit$forest
metadata:
  type: stat-fact
---

- Package: CRAN `blockForest` 0.2.7 (2026-01-14); imports Rcpp, Matrix, methods, survival; C++ fork of ranger (fast). Versions used: Novoloaca 0.2.6, Hornung paper 0.2.0. Not installed locally (re-checked 2026-12-11).
- Package's own tuning (`blockfor`) = OOB random search over block weights, NOT CV grid on mtry/nodesize. Novoloaca tuned it like the other RF methods ([[random_forest_implementation]]) as a benchmark choice; Herrmann 2021 used `blockfor` defaults.
Ordered steps:
1. `install.packages("blockForest")` (user runs).
2. `X` = numeric matrix, samples x all variables (cbind of blocks); `blocks` = list, one element per block, column indices of that block in X.
3. `y`: factor (2 levels) binary; numeric for regression; survival = 2-col matrix (col1 time, col2 status 1=event 0=censored) per docs, not a Surv object.
4. Optional supervised pre-filter of large blocks inside training folds only (paper: blocks > 2500 vars → top 2500 by univariate Cox p). **Modifiable:** cutoff 2500, filter statistic.
5. `fit <- blockfor(X, y, blocks, block.method = "BlockForest", num.trees = 2000, mtry = NULL, nsets = 300, num.trees.pre = 1500, splitrule = "extratrees", always.select.block = 0, ...)` — shown values = defaults. `mtry = NULL` → sqrt(p_m) per block (single number sum sqrt(p_m) for VarProb/SplitWeights). `...` → `blockForest()` (e.g. `num.threads`, `importance`, `seed`). **Modifiable:** block.method ("BlockForest" default; "RandomBlock", "BlockVarSel", "VarProb", "SplitWeights"), nsets, num.trees.pre, num.trees, splitrule, always.select.block.
6. Outputs: `fit$forest` (class blockForest), `fit$paramvalues` (tuned per-block values: w_m for BlockForest, b_m for RandomBlock), `fit$biased_oob_error_donotuse` (optimistic → never report; estimate performance by outer CV wrapping `blockfor`, [[nested_cv_supervised_integration]]).
7. Predict: `predict(fit$forest, data = Xtest, type = "response", num.threads = NULL, ...)` (predict.blockForest; Xtest = same columns/order as X). Classification/regression → `$predictions`; survival → `$predictions` is NULL, use `$chf` (cumulative hazard per sample) or `$survival` (= exp(-chf)) at `$unique.death.times`.
8. Variable importance: `importance = "permutation" | "impurity" | "impurity_corrected"` (blockForest() default "none"), pass via `...`.
- Diagnostic: inspect `fit$paramvalues`; near-uniform values = block signal not found (Novoloaca RV144 failure, [[blockforest_use_case]]).
- `always.select.block = k`: block k (e.g. clinical) always available for splitting = paper's 'mandatory clinical' variation; try as alternative, not default (benefit depends on clinical info content). Docs: with forced clinical block + >1 omics block, `block.method = "RandomBlock"` slightly better than BlockForest.
- Splitrule: "extratrees" (default; one random split point per variable, `num.random.splits = 1`) chosen because log-rank evaluation of all split points too costly in high-dim; extremely randomized trees ≈ or slightly better than full search. Other: "gini" (classification), "variance"/"maxstat" (regression), "logrank"/"C"/"maxstat" (survival).
- Cost: tuning fits nsets x num.trees.pre = 450,000 trees at defaults; reduce nsets for pilots (pkg examples use nsets = 10, explicitly unrealistic). Herrmann 2021 (n 35–735, p ~100k): slowest learner apart from SGL, mean ~80 min per CV fit, ~2× next slowest (grridge 39 min), ~10× Lasso/ranger.
- Failure modes: very few events → unstable C-index/OOB → unreliable tuned weights → BlockForest can fall below plain RSF; small n → overfit of M block params.

**Source:** Novoloaca2024-mq p.3–4, p.7; Hornung2019-mb p.3, p.6, p.10, p.13-16; Herrmann2021-pt p.5, p.7-8 (Table 4), p.12; pkg docs blockForest 0.2.7 (verified 2026-12-11, CRAN page + CRAN source R/blockfor.R, R/predict.R + rdrr.io blockfor/blockForest man pages; not run locally)
