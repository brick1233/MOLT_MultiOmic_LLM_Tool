---
name: plsda_implementation
description: mixOmics PLS-DA/sPLS-DA — plsda(), splsda(), tune.splsda() signature (test.keepX, folds, nrepeat, dist max.dist default, measure BER), perf/perf.assess, auroc, predict, plots; ordered srbct workflow
metadata:
  type: general-fact
---

- Fit: `plsda()`, sparse `splsda()` (`scale = TRUE` default, [[mixomics_data_input_requirements]]). Missing values tolerated via NIPALS → [[mixomics_missing_values_nipals]].
- Also `tune.plsda()` / generic `tune()`; parameter logic (ncomp, dist, keepX) → [[mixomics_parameter_tuning]]; metrics → [[mixomics_performance_assessment]].
Ordered workflow (Rohart2017-eg srbct example; calls verified installed mixOmics 6.34.0):
1. Filter to <10K features ([[mixomics_data_input_requirements]]); explore with `pca()` ([[pca_implementation]]).
2. ncomp: `fit <- plsda(X, Y, ncomp = K + 2)`; `pf <- perf(fit, validation = "Mfold", folds = 5, nrepeat = 10, progressBar = FALSE)`; `plot(pf)`; `pf$choice.ncomp` = matrix, rows overall/BER × columns max.dist/centroids.dist/mahalanobis.dist. **Modifiable:** folds, nrepeat (≥3, [[mixomics_parameter_tuning]]).
3. keepX: `tn <- tune.splsda(X, Y, ncomp = ncomp, test.keepX = grid, validation = "Mfold", folds = 5, nrepeat = 10, dist = "max.dist", measure = "BER")` → `tn$choice.keepX`, `tn$choice.ncomp$ncomp` (list; NULL if nrepeat < 3). Defaults: `ncomp = 1`, `test.keepX = NULL`, `folds = 10`, `nrepeat = 1`, `dist = "max.dist"`, `measure = "BER"`, `BPPARAM = SerialParam()`, `seed = NULL`. Paper: 5-fold × 10, grid length 39, tuned over 6 comps (Table 2); final model 3 comps, keepX = 10, 300, 30.
4. Final: `model <- splsda(X, Y, ncomp = ncomp, keepX = tn$choice.keepX)`; `selectVar(model, comp = )`.
5. Assess: `perf(model, validation = "Mfold", folds = 5, nrepeat = 10)` → `$error.rate`, `$error.rate.class`, `$features$stable`; or `perf.assess()`; `auroc(model, roc.comp = )` (complement only, [[mixomics_performance_assessment]]).
6. Plots: `plotIndiv(model, ellipse = TRUE, background = background.predict(model, comp.predicted = 2, dist = "max.dist"))` (prediction-area overlay → [[mixomics_prediction_distances]]); `plotVar()`; `plotArrow(model)` (start of arrow = sample in X space, tip = outcome); `cim(model)`; `plotLoadings(model, comp = , contrib = "max", method = "mean")` (pyramid barplot coloured by class with max (or `"min"`) mean/median; `contrib` default NULL = no class colouring; `method` default "mean").
7. New samples: `predict(model, newdata = Xtest, dist = )` → [[mixomics_prediction_distances]].

**Source:** mixomics.org/methods/spls-da/, mixomics.org/parameter-tuning/, mixomics.org/performance-assessment/ (accessed 2026-12-10); Rohart2017-eg p.6-11 (Table 2 p.9); pkg source github.com/mixOmicsTeam/mixOmics R/tune.splsda.R, NAMESPACE (verified 2026-12-10); pkg docs mixOmics 6.34.0 (installed, verified 2026-12-11)
