---
name: mixomics_missing_values_nipals
description: mixOmics missing values — NIPALS inside (s)PCA, (s)PLS, (s)PLS-DA tolerates NAs; nipals() and impute.nipals() (ncomp required) to impute via principal components
metadata:
  type: stat-fact
---

- NIPALS (Non-linear Iterative Partial Least Squares) integrated in (s)PLS, (s)PLS-DA, (s)PCA → dimension reduction runs on data containing NAs (PCA: SVD when complete, NIPALS when missing; pkg docs, verified 2026-12-10).
- `nipals(X, ncomp = 2, max.iter = 500, tol = 1e-06)` — direct decomposition with missing data.
- `impute.nipals(X, ncomp, ...)` — ncomp has no default; imputes NAs by reconstructing X̂ = t·diag(eig)·t(p) from components; docs advise enough components. Use when downstream method needs complete matrix.
- Not stated: maximum tolerable missingness fraction; NA handling in block / MINT methods. DIABLO-specific missingness workflow → [[diablo_missing_data_imputation]].
- Example data `liver.toxicity`. Ref: Wold H. 1973, NIPALS modelling, Multivariate Analysis–III, 383–407, doi 10.1016/b978-0-12-426653-7.50032-6.

**Source:** mixomics.org/methods/missing-values/ (accessed 2026-12-10); pkg source github.com/mixOmicsTeam/mixOmics R/pca.R, R/nipals.R, R/impute.nipals.R (verified 2026-12-10)
