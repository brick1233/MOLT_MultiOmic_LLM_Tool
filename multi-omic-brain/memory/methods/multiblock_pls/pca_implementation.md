---
name: pca_implementation
description: mixOmics PCA/sPCA — pca() (center=TRUE, scale=FALSE default) and spca() (scale=TRUE, keepX) signatures, tune.pca/tune.spca, plotIndiv, plotVar, selectVar, plotLoadings
metadata:
  type: general-fact
---

- `pca(X, ncomp = 2, center = TRUE, scale = FALSE, max.iter = 500, tol = 1e-09, logratio, multilevel)` (pkg docs, verified 2026-12-10). Default does NOT scale → set `scale = TRUE` if variables on different scales.
- `spca(X, ncomp = 2, center = TRUE, scale = TRUE, keepX = rep(ncol(X), ncomp), ...)`; keepX = variables kept per component.
- Tuning: `tune.pca()` (e.g. ncomp), `tune.spca()` → [[mixomics_parameter_tuning]].
- Plots/outputs: `plotIndiv()` samples, `plotVar()` correlation circle, `selectVar()`, `plotLoadings()`.
- NAs → NIPALS automatically ([[mixomics_missing_values_nipals]]); repeated measures → `multilevel` ([[mixomics_multilevel]]).

**Source:** mixomics.org/methods/spca/, mixomics.org/parameter-tuning/ (accessed 2026-12-10); pkg source github.com/mixOmicsTeam/mixOmics R/pca.R, R/spca.R, NAMESPACE (verified 2026-12-10)
