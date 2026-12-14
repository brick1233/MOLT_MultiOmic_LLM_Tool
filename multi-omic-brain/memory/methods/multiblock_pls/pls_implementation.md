---
name: pls_implementation
description: mixOmics PLS/sPLS — pls()/spls() signature (scale=TRUE, mode regression|canonical|invariant|classic), tune.pls/tune.spls over ncomp, keepX, keepY, perf.assess MSEP, predict, plots
metadata:
  type: general-fact
---

- Fit: `pls(X, Y, ncomp = 2, scale = TRUE, mode = c("regression","canonical","invariant","classic"), ...)`, default mode "regression"; `spls()` same + `keepX`, `keepY` (pkg docs, verified 2026-12-10).
- Tune: `tune.pls()`, `tune.spls()` or `tune()` (`test.keepX`, `test.keepY`), CV over `ncomp`, `keepX`, `keepY` → [[mixomics_parameter_tuning]].
- Evaluate: `perf.assess()` → MSEP; `predict()` on new data → [[mixomics_performance_assessment]].
- Plots: `plotIndiv()`, `plotVar()`, `selectVar()`, `plotLoadings()`.
- Missing values: NIPALS → [[mixomics_missing_values_nipals]]. Repeated measures: `multilevel` / `withinVariation()` → [[mixomics_multilevel]].
- Example data `liver.toxicity`, `linnerud`.

**Source:** mixomics.org/methods/spls/, mixomics.org/parameter-tuning/, mixomics.org/performance-assessment/ (accessed 2026-12-10); pkg source github.com/mixOmicsTeam/mixOmics R/pls.R, R/spls.R, R/tune.R (verified 2026-12-10)
