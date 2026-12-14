---
name: sgcca_implementation
description: sGCCA/rGCCA in R — RGCCA::rgcca (method "rgcca"|"sgcca", connection, tau, sparsity, ncomp) and mixOmics::wrapper.sgcca (design default full, penalty, keepX, ncomp 1); default args used in Singh benchmark
metadata:
  type: general-fact
---

Package pointers (not from papers):
- R `RGCCA` 3.0.3 (CRAN; NOT installed locally, rechecked 2026-12-11 → signature from GitHub source only): `rgcca(blocks, connection, tau = 1, ncomp = 1, scheme, scale, ..., method = "rgcca", sparsity = 1, response, superblock, NA_method, ...)`. `method = "sgcca"` + `sparsity` for sparse; `method = "rgcca"` + `tau` shrinkage; `connection` = design matrix C.
- mixOmics (installed 6.34.0, formals verified): `wrapper.sgcca(X, design = 1 - diag(length(X)), penalty = NULL, ncomp = 1, keepX, mode = "canonical", scale = TRUE, tol = .Machine$double.eps, max.iter = 1000, near.zero.var = FALSE, all.outputs = TRUE)` — `penalty` (L1) or `keepX` (variables per block per component). Default design = fully connected (all off-diagonal 1) → set explicitly if weaker links wanted. **Modifiable:** design, keepX/penalty, ncomp (default only 1).
- Default args in Singh2019-wx sGCCA benchmark (via mixOmics wrapper): scheme="horst", mode="canonical", scale=TRUE, init="svd.single", tol=.Machine$double.eps, max.iter=1000. scheme and init are internal in 6.34.0 (no argument) → not user-settable via wrapper.sgcca; use RGCCA for other schemes.
- Input: blocks with same samples matched by row; centered + scaled (objective assumes normalized, centered, scaled blocks, [[sgcca_rgcca_framework]]).

**Source:** Baiao2025-kl p.2; Singh2019-wx supp p.8; pkg source github.com/cran/RGCCA R/rgcca.R, github.com/mixOmicsTeam/mixOmics R/wrapper.sgcca.R (verified 2026-12-10); pkg docs mixOmics 6.34.0 (installed, verified 2026-12-11)
