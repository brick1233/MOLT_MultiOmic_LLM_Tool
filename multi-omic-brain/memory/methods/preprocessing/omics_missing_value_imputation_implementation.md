---
name: omics_missing_value_imputation_implementation
description: R steps for within-block omics imputation — imputeLCMD model.Selector splits MAR vs left-censored features, impute.MAR.MNAR (pass WHOLE selector list; hard-coded KNN K=15, SVD K=2, QRILC tune.sigma=0.3), MinDet/MinProb/QRILC, pcaMethods bpca/ppca/llsImpute, missMDA imputeMFA; args/defaults verified on installed pkgs; orientation; failure modes
metadata:
  type: general-fact
---

Paper names methods only, no R calls; mapping below from installed pkg code (not from paper).
Installed (checked 2026-12-11): mice 3.20.0, mixOmics 6.34.0, imputeLCMD 2.1 (+ tmvtnorm 1.7, norm 1.0-11.1), pcaMethods 2.2.0, impute 1.84.0, missMDA 1.23, MOFA2 1.20.2. NOT installed: missForest, MsCoreUtils → user installs via `!`.

Ordered steps, one block at a time:
1. Filter features with high missingness first (threshold → [[multiomics_filter_log_zscore_pipeline]]); log-transform before imputing.
2. Classify missingness per feature: `ms <- imputeLCMD::model.Selector(dataSet.mvs)` (single arg, no tuning args) → unnamed list of 2: first element = 0/1 vector per feature (1 = MAR/MCAR, feature mean > estimated censoring threshold; 0 = left-censored/MNAR, mean ≤ threshold), second = censoring threshold.
3. Hybrid impute: `imputeLCMD::impute.MAR.MNAR(dataSet.mvs, ms, method.MAR = "KNN", method.MNAR = "QRILC")` (shown = code defaults) — pass the WHOLE list `ms` (impute.MAR indexes the selector's first element internally), although help says "binary vector". **Modifiable:** method.MAR ∈ "MLE","SVD","KNN"; method.MNAR ∈ "QRILC","MinDet","MinProb". Roxygen says MAR default MLE, code default KNN (confirmed) → set explicitly.
   - Hard-coded inside wrapper, not settable: KNN = `impute::impute.knn(k = 15, rowmax = 0.99, colmax = 0.99, maxp = 1500, rng.seed = random)` → stochastic, `set.seed()` first; SVD K = 2 (warns when few columns); MLE via norm; QRILC `tune.sigma = 0.3` (standalone default 1); MinDet/MinProb own defaults (q = 0.01).
   - Other K/q/tune.sigma → two steps: `x <- impute.MAR(dataSet.mvs, ms, method = "KNN")` (impute.MAR default method "MLE"), then `impute.QRILC`/`impute.MinDet`/`impute.MinProb` on `x` with own args. Custom K: `impute.wrapper.KNN(dataSet.mvs, K)` / `impute.wrapper.SVD(dataSet.mvs, K)` (K has no default) on MAR rows only (inference).
4. MNAR-only alternatives (low-abundance assumption):
   - `impute.MinDet(dataSet.mvs, q = 0.01)`: per-sample q-th quantile (≈ LOD-type single value).
   - `impute.MinProb(dataSet.mvs, q = 0.01, tune.sigma = 1)`: random N(sample q-quantile, median SD of features with >50% observed × tune.sigma) (≈ RTI); stochastic → set seed.
   - `impute.QRILC(dataSet.mvs, tune.sigma = 1)`: per-sample quantile regression → truncated-normal Gibbs draws (tmvtnorm); returns list (imputed matrix first, per-sample QR fits second); stochastic → set seed.
   **Modifiable:** q, tune.sigma.
5. Global/local model alternatives (pcaMethods 2.2.0): `res <- pcaMethods::pca(object, method, nPcs = 2, scale = c("none","pareto","vector","uv"), center = TRUE, completeObs = TRUE, subset = NULL, cv = c("none","q2"), ...)`; method ∈ `listPcaMethods()` = "svd","nipals","rnipals","bpca","ppca","svdImpute","robustPca","nlpca","llsImpute","llsImputeAll"; method omitted → svd if complete, nipals if NAs. Completed matrix: `completeObs(res)` (exported; tested: bpca on 10 × 40 → complete 10 × 40). Local LS: `llsImpute(Matrix, k = 10, center = FALSE, completeObs = TRUE, correlation = "pearson", allVariables = FALSE, maxSteps = 100)`; few complete features → `allVariables = TRUE` (help example). Orientation pcaMethods: samples in ROWS, variables in columns (tested: scores n × nPcs; ExpressionSet auto-transposed) — opposite of imputeLCMD. **Modifiable:** method, nPcs, k.
6. Multi-block within-sample gaps, MFA framework (missMDA 1.23): `res <- missMDA::imputeMFA(X, group, ncp = 2, type = rep("s", length(group)), method = c("Regularized","EM"), row.w = NULL, coeff.ridge = 1, threshold = 1e-06, ind.sup = NULL, num.group.sup = NULL, seed = NULL, maxiter = 1000, ...)`; X = data.frame samples × features, blocks as consecutive column groups; `group` = number of columns per block; type "s" scales variables to unit variance, "c" centres only, "n" categorical. Output `res$completeObs` (observed values kept) → `FactoMineR::MFA`. Help advises "Regularized" (EM overfits with many NAs). **Modifiable:** ncp (per block `estim_ncpPCA(X, ncp.min = 0, ncp.max = 5, method = c("Regularized","EM"), scale = TRUE, method.cv = c("gcv","loo","Kfold"), nbsim = 100, pNA = 0.05, threshold = 1e-04)`; "loo" slow), method, type.
7. Validate: mask observed values, re-impute, compute error (recipe [[diablo_missing_data_imputation]]); benchmark requirements (observed values unchanged etc.) → [[imputation_benchmark_design]].
- Orientation: imputeLCMD = features × samples (model.Selector uses rowMeans per feature; QRILC/MinDet loop columns as samples) → transpose mixOmics-style samples × features input; pcaMethods and missMDA = samples × features ([[mofa_diablo_matrix_orientation]]).
- Failure modes:
  - Passing the selector's first element (0/1 vector) instead of whole list `ms` → wrong: method.MAR = "KNN" errors "invalid 'times' argument" (from impute.knn) when feature 1 is MAR; MLE/SVD run SILENTLY, MAR-imputing only row 1 (or nothing if feature 1 is MNAR) and sending everything else to the MNAR imputer (verified on simulated data 2026-12-11).
  - Assuming impute.MAR.MNAR's QRILC uses tune.sigma = 1 (it uses 0.3).
  - MinDet/MinProb/LOD on MAR features shrinks variance + biases toward low values; KNN/BPCA on left-censored features overestimates low abundances.
  - KNN/MinProb/QRILC random → unseeded runs not reproducible.
  - imputeLCMD Depends on tmvtnorm, norm, pcaMethods, impute (Bioc) → all installed here; install all on a new machine.
- mixOmics-native alternative: `impute.nipals(X, ncomp, ...)` → [[mixomics_missing_values_nipals]].

**Source:** Song2020-wr p.5-6 (Table 4), p.12; pkg docs + code imputeLCMD 2.1, pcaMethods 2.2.0, impute 1.84.0, missMDA 1.23 (installed; formals + impute.MAR.MNAR body + pcaMethods orientation test run 2026-12-11)
