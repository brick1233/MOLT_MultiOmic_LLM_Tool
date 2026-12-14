---
name: latent_factor_survival_prediction
description: Using multi-omic latent factors (MOFA) as predictors of time-to-event outcome — univariate Cox on scaled sign-aligned factors, multivariate Cox with CV Harrell's C vs PCA / ridge-Cox baselines, KM with maxstat cut-points; leakage caveats
metadata:
  type: stat-fact
---

Design (Argelaguet2018-to, CLL time to next treatment, N = 174, 96 events):
1. Univariate association: Cox model per factor. Scale all predictors so hazard ratios are comparable. Flip factor sign so HR ≥ 1 (factors are sign-invariant). Wald P-values, FDR across factors (paper: 3/10 factors at FDR < 1%).
2. Prediction: multivariate Cox on all K factors. Harrell's C-index from stratified 5-fold CV. **Modifiable:** folds, K.
3. Baselines (always include): Cox on top 10 PCs per single view and on concatenated views (missing values set to feature-wise mean); ridge-penalised Cox on all features of a view (R `glmnet`); MOFA refit on subsets of views; established clinical covariates. Result: MOFA factors > PCA PCs, single features and subset-view MOFA; ≈ clinical covariates.
4. Visualisation: Kaplan–Meier per factor, 2 groups split at cut-point from maximally selected rank statistics (R `survminer`, Hothorn & Lausen 2003), log-rank P.
- R calls (general practice, not from paper): `survival::coxph(Surv(time, status) ~ ., data = df)`; ridge Cox `glmnet::cv.glmnet(x, y, family = "cox", alpha = 0)` with `y = Surv(...)`. `survminer::surv_cutpoint` not installed locally → unverified.
- Caveats (not stated in source): optimised KM cut-point inflates log-rank P → descriptive only. Paper does not say whether MOFA was refit inside CV folds. An unsupervised fit on all samples (incl. test folds) is transductive and mildly optimistic → for a strict estimate refit MOFA per training fold and project test samples, or report as exploratory. Small n with few events → C-index unstable ([[integration_robustness_sample_size]]).

**Source:** Argelaguet2018-to p.5-6, p.10-11
