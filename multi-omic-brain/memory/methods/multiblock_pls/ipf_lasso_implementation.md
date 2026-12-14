---
name: ipf_lasso_implementation
description: Cox Lasso + IPF-Lasso in R — glmnet cv.glmnet(family='cox', penalty.factor), ipflasso cvr.adaptive.ipflasso (two-step) / cvr2.ipflasso (candidate penalty factors); Herrmann settings
metadata:
  type: stat-fact
---

Baseline naive Cox Lasso (glmnet 5.2 installed, verified):
1. `cv.glmnet(x, y = survival::Surv(time, status), family = "cox", nfolds = 10, type.measure = "default", foldid = NULL)`; cox default measure = partial-likelihood deviance; `"C"` = Harrell C. `glmnet` defaults `alpha = 1`, `standardize = TRUE`, `penalty.factor = rep(1, nvars)`.
2. **Modifiable:** `penalty.factor = 0` on clinical columns → unpenalized clinical (favoring); per-block constants = manual IPF-Lasso.
3. Fix `foldid` stratified by event status for reproducible CV (Herrmann stratified outer folds by event status).
IPF-Lasso (pkg ipflasso; not installed → CRAN refman):
1. `blocks` = list of column-index vectors partitioning 1:p.
2. Fixed penalty factors: `cvr.ipflasso(X, Y, family = "cox", type.measure, standardize = TRUE, alpha = 1, blocks, pf, nfolds, ncv)`; `pf` = one factor per block. Herrmann Table 1 used this function, with pf from their own step 1.
3. Two-step automatic: `cvr.adaptive.ipflasso(X, Y, family = "cox", type.measure, standardize = TRUE, alpha, type.step1, blocks, nfolds, ncv)`; `alpha` = step-1 mixing (0 ridge, 1 Lasso); `type.step1` "sep" (per block) | "comb" (whole X); if omitted → "sep" for Lasso, "comb" for ridge → set `"sep"` explicitly for Herrmann's ridge-per-block. Penalty-factor rule (1/mean |step-1 coef|, zero-mean blocks excluded) → [[block_penalized_lasso_framework]]; all blocks zero → no step 2. `ncv` = CV repeats.
4. Herrmann setting: step 1 separate ridge per block, arithmetic mean; 5-fold CV step 1, 10-fold step 2 (a single `nfolds` arg → different folds per step may need custom code; unverified).
5. Candidate grid alternative: `cvr2.ipflasso(X, Y, family, type.measure, standardize = TRUE, alpha = 1, blocks, pflist, nfolds, ncv, nzeromax = +Inf, plot = FALSE)`; `pflist` = candidate penalty-factor vectors, e.g. list(c(1,1), c(1,2), c(2,1)). **Modifiable:** pflist grid.
6. Predict: `ipflasso.predict(object, Xtest)`.
- Failure modes (Herrmann): long and variable runtime on low-event data (up to 50 h per fit, COAD/KIRP ~9-12% events); 9.7% failed fits overall; output strongly group-sparse (~7 vars, mostly clinical; cnv/rna dropped).

**Source:** Herrmann2021-pt p.4-7 (Table 1, Table 4); pkg docs glmnet 5.2 (installed, verified 2026-12-11); pkg docs ipflasso (CRAN refman, not installed, verified 2026-12-11)
