---
name: stacked_generalization_implementation
description: Stacked generalization setup — R SuperLearner (Novoloaca 2.0-28; not installed), RF base learner per block via screen wrappers, convex NNLS meta-combination, CV.SuperLearner outer + internal V-fold, out-of-fold base predictions
metadata:
  type: stat-fact
---

- Package: R `SuperLearner` (Novoloaca 2.0-28). Not installed locally (checked 2026-12-11); signature below from CRAN source, not run.
- Base learner: random forest per block (chosen over Ghaemi 2019's Elastic Net for RF's demonstrated classification accuracy, Fernandez-Delgado 2014). RF tuning → [[random_forest_implementation]].
- Meta-combination: convex combination (rationale → [[stacked_generalization_framework]]).
- Tuning: two-level nested CV + RF out-of-bag error to tune RF hyperparameters and generate predictions at base and meta levels. Base predictions fed to meta-learner must be out-of-fold to avoid leakage.
Ordered steps (inference from pkg API; Novoloaca code not given):
1. `X` = data.frame of concatenated blocks w/ block-prefixed column names; `Y` numeric 0/1 for binary.
2. Per block a screen function returning logical column mask, e.g. `screen.mRNA <- function(Y, X, ...) grepl("^mRNA_", colnames(X))`.
3. `SL.library = list(c("SL.randomForest", "screen.mRNA"), c("SL.randomForest", "screen.miRNA"), ...)` → one RF per block. **Modifiable:** base learner per block (e.g. `SL.glmnet` = Ghaemi-style), tuned RF variants via `create.Learner("SL.randomForest", tune = list(mtry = ..., nodesize = ...))`.
4. `fit <- SuperLearner(Y, X, newX = NULL, family = binomial(), SL.library, method = "method.NNLS", id = NULL, verbose = FALSE, control = list(), cvControl = list(), obsWeights = NULL)` — shown = defaults except family; `family` default `gaussian()`. `method.NNLS` = non-negative least squares weights normalised to sum 1 (convex); alternatives `method.NNloglik`, `method.AUC`. `fit$coef` = block weights. **Modifiable:** method.
5. Internal CV for out-of-fold base predictions: `cvControl = list(V = 10L, stratifyCV = FALSE, shuffle = TRUE, validRows = NULL)` (SuperLearner.CV.control defaults); set `stratifyCV = TRUE` for imbalanced binary; `id = <subject_key>` keeps repeated samples of a subject in one fold.
6. Honest performance: outer loop `CV.SuperLearner(Y, X, V = ..., family, SL.library, method)` → [[nested_cv_supervised_integration]].

**Source:** Novoloaca2024-mq p.4, p.6; pkg docs SuperLearner CRAN source R/SuperLearner.R + rdrr.io SuperLearner.CV.control (verified 2026-12-11; pkg not installed, not run)
