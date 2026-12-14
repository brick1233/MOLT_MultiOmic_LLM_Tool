---
name: cca_implementation
description: CCA/rCCA/sparse CCA in R — mixOmics rcc() ridge vs shrinkage + tune.rcc() grids, PMA::CCA penalised CCA + CCA.permute; scaling (rcc has no scale arg)
metadata:
  type: general-fact
---

Package pointers (not from papers):
- mixOmics (installed 6.34.0, formals verified) `rcc(X, Y, ncomp = 2, method = c("ridge","shrinkage"), lambda1 = 0, lambda2 = 0)`. lambda1/lambda2 used only with method = "ridge"; "shrinkage" estimates them with Strimmer's formula.
- Tune ridge lambdas: `tune.rcc(X, Y, grid1 = seq(0.001, 1, length = 5), grid2 = seq(0.001, 1, length = 5), validation = c("loo","Mfold"), folds = 10, BPPARAM = SerialParam(), seed = NULL)`; default validation = "loo". **Modifiable:** grid1/grid2, validation.
- Plots: `plotIndiv()`, `plotVar()`.
- `rcc()` has no scale argument → center + scale features manually before fitting.
- Penalised (sparse) CCA, Witten & Tibshirani: R `PMA` (CRAN 1.2-4; NOT installed locally, rechecked 2026-12-11 → from GitHub source) `CCA(x, z, typex, typez, penaltyx, penaltyz)`, `standardize = TRUE` default; tune via `CCA.permute` (grid args plural: `penaltyxs`, `penaltyzs`).

**Source:** Baiao2025-kl p.2 (methods cited); mixomics.org/methods/rcca/, mixomics.org/parameter-tuning/ (accessed 2026-12-10); pkg source github.com/mixOmicsTeam/mixOmics R/rcc.R, R/tune.rcc.R; github.com/cran/PMA R/CCA.R (verified 2026-12-10); pkg docs mixOmics 6.34.0 (installed, verified 2026-12-11)
