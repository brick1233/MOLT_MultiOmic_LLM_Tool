---
name: mixkernel_implementation
description: mixKernel 0.9-2 R workflow — compute.kernel per block → cim.kernel → combine.kernels(method STATIS/sparse/full-UMKL, knn=5, rho=20) → kernel.pca → kernel.pca.permute → plotVar.kernel.pca; install deps, defaults, failure modes
metadata:
  type: general-fact
---

Package: CRAN `mixKernel` 0.9-2 (2025-04-19); Depends mixOmics, ggplot2, reticulate (>= 1.14); Imports vegan, phyloseq (Bioconductor), LDRTools, quadprog, psych, corrplot, Matrix. Not installed locally (mixOmics 6.34.0, quadprog 1.5.8, reticulate 1.47.0 present; vegan, LDRTools, phyloseq missing) → user installs `BiocManager::install("phyloseq")`, then `install.packages(c("vegan","LDRTools","mixKernel"))`. Tutorial mixomics.org/mixkernel/.
Steps:
1. Per block, samples in identical row order, no NA (compute.kernel rejects NA; paper imputed env. vars by kNN, k = 5, DMwR). **Modifiable:** imputation.
2. `compute.kernel(X, kernel.func = "linear", ..., test.pos.semidef = FALSE)`. kernel.func: "linear" (default; `scale = TRUE` → centre+unit-variance then X Xᵀ), "gaussian.radial.basis" (`sigma = 1` = inverse width, `scale = TRUE`), "abundance" (`method = "bray"` default, vegan dissimilarity), "phylogenetic" (`phylogenetic.tree` required, `method = "wunifrac"` default | "unifrac"), "poisson" (`normalization = "deseq"` | "mle" | "quantile"), "kidentity" (precomputed kernel), or user function. **Modifiable:** kernel.func + args per block. Set `test.pos.semidef = TRUE` for dissimilarity-based kernels (see framework).
3. `cim.kernel(<name1> = K1, <name2> = K2, ..., scale = TRUE, method = "circle")` → corrplot of pairwise kernel cosine similarities (STATIS/RV-like); returns matrix invisibly.
4. `combine.kernels(<name1> = K1, ..., scale = TRUE, method = c("full-UMKL","STATIS-UMKL","sparse-UMKL"), knn = 5, rho = 20)`; default method = "full-UMKL". `scale = TRUE` → cosine-normalise + centre each kernel. `knn` (kNN graph size) used by full/sparse only; `rho` (ADMM augmented-Lagrangian) full-UMKL only. Returns class kernel/metaKernel list: `kernel`, `X`, `weights`. **Modifiable:** method, knn, rho. Inspect `$weights` (sparse → zeros = dropped blocks).
5. `kernel.pca(K, ncomp = nrow(K$kernel))` (default all n components) → `variates$X`, `prop_expl_var$X`, `cum.var`; `plot()` S3 / mixOmics `plotIndiv` for sample plot. Note: `$sdev` stores eigenvalues, not their square roots (doc mismatch).
6. `kernel.pca.permute(kpca.result, ncomp = 1, ..., directory = NULL)`: one named arg per block = vector (length = block ncol) of group labels; same label → permuted together; NA → skipped. Per-variable: `blockname = colnames(Xblock)`; grouped e.g. taxa at phylum/order level, genes at functional level. `directory` caches permuted kernels as .rds. Adds `cc.distances`, `cc.variables`, `cc.blocks`. **Modifiable:** ncomp (axes scored), grouping level.
7. `plotVar.kernel.pca(object, blocks = unique(object$cc.blocks), ndisplay = 5, ncol = 2)` → top variables per block by Crone-Crosby distance; needs step 6 first (no check).
8. Optional follow-up: enrichment of top variables against the block's input feature list as background (paper: top-10 mRNAs vs 2,000 input mRNAs, topGO Fisher, 10% level).
Failure modes:
- combine.kernels: blocks must be named + unique and class "kernel"; checks only equal column count, NOT sample names → misaligned rows pass silently; align before step 2.
- Permutation cost scales with kernel cost × number of groups (weighted UniFrac ~9 h single core; combining 3 kernels ~5 s, 16 GB, 1 CPU); use `directory` caching, coarser groups.
- `select.features()` (later kernel feature selection; methods "kernel"|"kpca"|"graph", `keepX` or `lambda`) runs Python via reticulate → extra setup; not in this paper.

**Source:** Mariette2018-lf supp p.1-3, p.10; pkg source github.com/cran/mixKernel R/compute.kernel.R, R/kernels.R, R/combine.kernels.R, R/kernel.pca.R, R/kernel.pca.permute.R, R/plotVar.kernel.pca.R, R/cim.kernel.R, R/select.features.R, DESCRIPTION; pkg docs mixKernel 0.9-2 (verified 2026-12-11, from CRAN source, not run locally)
