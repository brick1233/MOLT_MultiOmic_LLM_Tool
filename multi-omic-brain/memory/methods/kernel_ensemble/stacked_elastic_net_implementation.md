---
name: stacked_elastic_net_implementation
description: Ghaemi-style late integration in R glmnet — per-block elastic net, EN meta-learner on out-of-fold block predictions, alpha+lambda grid in inner CV, subject-grouped folds synchronized across levels; verified glmnet 5.2 args
metadata:
  type: stat-fact
---

Design (Ghaemi2019-nb): same learner (EN) on every block; variable = block. Continuous outcome (gestational age); same recipe works for binomial outcome via `family`.

Ordered steps (R, glmnet 5.2):
1. Per block: samples x features matrix, rows aligned across blocks by sample ID; impute NAs first (Ghaemi: per-feature random-forest imputation, Stekhoven & Bühlmann = missForest approach, pkg not installed; [[missing_data_method_choice]]). `glmnet` standardizes by default (`standardize = TRUE`).
2. Outer folds by subject: `foldid_outer <- as.integer(factor(<subject_key>))` (leave-one-subject-out; all samples of a subject left out together because repeated samples violate EN independence assumption). Same fold vector for ALL blocks and meta level (synchronized).
3. Per outer fold, per block: inner CV on training subjects only, inner `foldid` also by subject. Tune alpha by looping a grid over `cv.glmnet(x, y, alpha = a, foldid = foldid_inner)` (cv.glmnet tunes lambda only; alpha default 1 = lasso; `nlambda` default 100). Pick (alpha, lambda) by min CV error. **Modifiable:** alpha grid (Ghaemi: exhaustive grid, values in Supp Fig S1, not seen), `lambda.min` vs `lambda.1se`, `type.measure` (default "default" = MSE for gaussian).
4. Predict held-out subject with each block model → blinded block predictions.
5. Meta features for training subjects must also be out-of-fold: `cv <- cv.glmnet(..., foldid = foldid_inner, keep = TRUE)`; `cv$fit.preval` = prevalidated predictions, n x (number of fitted lambdas, ≤ nlambda); column of chosen lambda = `cv$fit.preval[, cv$index["min", 1]]` (or `["1se", 1]`) (verified locally glmnet 5.2). Paper only states folds synchronized so stack inputs blinded to same subject; exact inner mechanism not described (this step = standard approach, inference).
6. Meta-learner: EN on n x n_blocks matrix of block predictions (same inner tuning). Weights = EN coefficients (unconstrained; non-negative option → [[stacked_generalization_framework]]).
7. Report only blinded outer predictions. Ghaemi training-set prediction per sample = median of predictions from all models that had that subject in training.
8. Metric: Ghaemi used Spearman correlation P-value predicted vs true; **Modifiable:** add RMSE/MAE or R2 for effect-scale interpretation.
9. Post-fit: block ablation → [[late_integration_block_ablation]]; bootstrap feature reduction + correlation network of retained features → [[bootstrap_feature_reduction]].
- Failure modes: tuning alpha/lambda on full data (leak); sample-level instead of subject-level folds (optimistic); meta-learner fit on in-sample block predictions (overweights overfit blocks).
- Original scripts: nalab.stanford.edu/multiomics-pregnancy/ (language not stated in paper).

**Source:** Ghaemi2019-nb p.2, p.3, p.4, p.5, p.7; pkg docs glmnet 5.2 (verified locally 2026-12-11)
