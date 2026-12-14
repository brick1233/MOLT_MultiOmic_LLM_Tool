---
name: ipca_use_case
description: (s)IPCA in mixOmics — unsupervised single-omics exploration combining PCA + ICA to denoise and give statistically independent components; ipca()/sipca() signatures and defaults; use, framework and functions in one atom
metadata:
  type: stat-fact
---

- Use: exploratory, single omics, unsupervised (as PCA, [[pca_use_case]]), when PCA components look noisy / want biologically more meaningful components.
- Framework: PCA then Independent Component Analysis (ICA) as denoising step, maximising statistical independence between components. Sparse IPCA (sIPCA) selects key variables per component.
- Calls (verified installed mixOmics 6.34.0): `ipca(X, ncomp = 2, mode = "deflation", fun = "logcosh", scale = FALSE, w.init = NULL, max.iter = 200, tol = 1e-04)`; `sipca(X, ncomp = 3, mode = c("deflation", "parallel"), fun = c("logcosh", "exp"), scale = FALSE, max.iter = 200, tol = 1e-04, keepX = rep(50, ncomp), w.init = NULL)`. Default does NOT scale → set `scale = TRUE` if variables on different scales. **Modifiable:** ncomp, mode, fun (ICA contrast), keepX (sIPCA, default 50/component).
- Outputs/plots: `plotIndiv()`, `plotVar()`, `selectVar()`, `plotLoadings()`.
- Data example `liver.toxicity`; case study sIPCA Liver Toxicity.
- Refs: Yao, Coquery, Lê Cao 2012 BMC Bioinformatics 13:24; Comon 1994 Signal Processing 36(3); Hyvärinen & Oja 2000 Neural Networks 13(4).

**Source:** mixomics.org/methods/sipca/ (accessed 2026-12-10); pkg docs mixOmics 6.34.0 (installed, formals verified 2026-12-11)
