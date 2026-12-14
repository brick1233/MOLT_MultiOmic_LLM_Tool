---
name: nested_cv_supervised_integration
description: Evaluation design for supervised multi-omic classifiers - 5-fold CV x 40 repetitions, nested CV for sparsity tuning, caret stratified folds, null scenario; built-in full-data tune/perf (DIABLO) leaks; model-selection optimism, in-fold prefiltering
metadata:
  type: stat-fact
---

- Outer: 5-fold CV, 40 repetitions (sims: 40 simulated datasets; real data: 40 repeats of 5-fold CV); report median MCC + IQR across repetitions (metric choice: [[mcc_vs_f1_metric_choice]]).
- Hyperparameters tuned per repetition inside training folds: nested CV for sparsity (DIABLO keepX, SIDA penalty); CV + out-of-bag error for RF mtry/leaf size; two-level nested CV + OOB for stacking (base + meta levels).
- Balanced (stratified) folds via R caret (function not named in paper). caret 7.1.0 (verified 2026-12-11): `caret::createMultiFolds(y, k = 10, times = 5)` → repeated stratified folds, returns TRAINING indices (use k = 5, times = 40); `caret::createFolds(y, k = 10, list = TRUE, returnTrain = FALSE)` → returns TEST indices by default. Stratifies on class of factor y.
- Pitfall: tool-provided tune/perf functions run CV only on data passed in → if run on full dataset, information leaks → inflated performance; wrap tuning inside outer folds. Verified for mixOmics: `tune.block.splsda` and `perf.sgccda` cross-validate only within supplied X/Y, no outer hold-out (pkg source, verified 2026-12-10).
- Same leakage class in deep pipelines: early stopping / model selection on test data (verified example: [[mogat_implementation]]).
- Pitfall: selecting best block post hoc (RF_Max_Single_View) inflates performance even on pure noise.
- Include noise-only (null) scenario to check specificity: valid methods should give MCC ~ 0.
- Picking best of several approaches/variants by CV estimate → optimistically biased; fixes: report worst estimate among tried approaches (conservative) or nested CV (model selection inside outer loop) (Hornung2019-mb p.9).
- Supervised feature pre-filter (e.g. top 2500 by univariate Cox p) must run on training folds inside CV (Hornung2019-mb p.15).
- Unsupervised steps outside CV (e.g. kNN imputation of clinical block before CV) = incomplete CV; for imputation judged negligible bias (Hornung 2015 cited), other steps may not be (Hornung2019-mb p.14).
- Cross-dataset method comparison: one-sided paired t-test on per-dataset mean metric (datasets independent, non-overlapping samples), Holm adjustment across variants; post-hoc dataset exclusion risks fishing for significance (Hornung2019-mb p.4-6).
- Survival-specific evaluation (C undefined under heavy censoring, ibrier, failures) → [[survival_prediction_evaluation]].
- Repeated measures (several samples per subject): folds must split by subject, not sample, at every level → [[grouped_cv_repeated_measures]].

**Source:** Novoloaca2024-mq p.5-7; github.com/mixOmicsTeam/mixOmics R/tune.block.splsda.R (verified 2026-12-10); Hornung2019-mb p.4-6, p.9, p.14-15; Ghaemi2019-nb p.3; pkg caret 7.1.0 createFolds/createMultiFolds formals (installed, verified 2026-12-11)
