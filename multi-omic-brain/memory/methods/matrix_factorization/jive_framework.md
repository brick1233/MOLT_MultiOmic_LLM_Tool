---
name: jive_framework
description: JIVE — PCA extension decomposing each omics block into joint low-rank + individual low-rank + noise; mixed factor type; ranks by permutation; r.jive::jive signature, missing-data handling, factor extraction
metadata:
  type: stat-fact
---

JIVE (Lock 2013): PCA extension. Each X_i = J_i (joint low-rank, shared across blocks) + A_i (individual low-rank, block-specific) + E_i (residual noise); fit by minimising overall sum of squared residuals.
- Use: quantify variation shared across vs within datasets; dimensionality reduction; rank constraints avoid overfitting.
- Unsupervised, linear, matched samples; no explicit noise/uncertainty model.
- Assumptions (Rappoport description): joint and individual parts orthogonal/uncorrelated (J A^t = 0); rank(J) = r, rank(A_i) = r_i; blocks normalised to equal Frobenius norm so each omic weighs equally; penalty term encourages variable sparsity.
- Factor type: mixed. One joint score matrix S shared across omics + omics-specific individual structures (X_i = U_i S + A_i + E_i).
- R `r.jive` 2.4 (CRAN; not installed locally, source-checked): `jive(data, rankJ = 1, rankA = rep(1, length(data)), method = "perm", dnames = names(data), conv = "default", maxiter = 1000, scale = TRUE, center = TRUE, orthIndiv = TRUE, est = TRUE, showProgress = TRUE)`; `data` = list of features × samples matrices. `method`: "perm" (permutation rank estimation, as in original), "given" (uses rankJ/rankA), "bic". `scale = TRUE` divides each centred block by its Frobenius norm (× sqrt of total entries) → equal-weight normalisation above. **Modifiable:** `method`, `rankJ`, `rankA`, `scale`.
- Missing values: every block passed through `SVDmiss` (iterative SVD completion) before centring/scaling; stops 'Unable to complete matrix, too much missing data'. Blocks `rbind`-stacked → all blocks need same aligned sample columns; missing samples coded NA. Cantini p.4: JIVE copes with partially shared samples; whole-NA sample columns untested.
- Getting factors (momix): no score matrix returned. Stack `fit$joint[[j]]` by rbind, `svd()`, factors = `svd$v %*% diag(svd$d)` (first rankJ cols); metagenes = block rows of `svd$u`.
- Cantini benchmark: survival-associated factors in 7/10 TCGA cancers (best p in AML 1e-3, liver 1e-4). Best breast JI vs ER/PR/HER2 and COCA (JI = ARI = 0.4). Weakest with iCluster on single-cell (C-index 0.23).

**Source:** Baiao2025-kl p.3; Rappoport2018-mj p.6-7; Cantini2021-zy p.4-8, p.10; momix scripts/runfactorization.R; pkg docs r.jive 2.4 (CRAN source R/jive.r, verified 2026-12-11)
