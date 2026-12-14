---
name: umkl_framework
description: UMKL model — per-block kernels cosine-normalised + centred, combined as convex weighted sum; STATIS (eigenvector of kernel-cosine matrix), sparse/full (kNN-topology preservation, QP/ADMM); dissimilarity→kernel by double centring; KPCA + Crone-Crosby permutation importance
metadata:
  type: stat-fact
---

Meta-kernel K* = Σ_m β_m K_m, β_m ≥ 0, Σ β_m = 1 (convex combination of per-block kernels over same n samples).
- Preprocessing: dissimilarity d → similarity by double centring K = −½ J d J (J = centring matrix; Lee & Verleysen); per supp formula and package code the raw (unsquared) d is used. Each kernel cosine-normalised K_ij/√(K_ii K_jj) to remove scale effects, and centred.
- Caveat (inference, not stated in source): double centring of a non-Euclidean dissimilarity (e.g. Bray-Curtis, raw d) is not guaranteed PSD; authors report their 8 kernels PSD; check with `test.pos.semidef = TRUE` ([[mixkernel_implementation]]).
- Kernel similarity: C_mm' = ⟨K_m, K_m'⟩_F / (‖K_m‖_F ‖K_m'‖_F) (cosine/RV-like).
- STATIS-UMKL: β ∝ leading eigenvector of C, normalised to sum 1 → consensus; upweights kernels correlated with others; no tuning.
- full-UMKL: β minimising distortion between meta-kernel and kNN graphs of all input kernels (topology preservation); solved by ADMM (quadprog QP steps), tuning knn, rho. Tends to upweight atypical kernels.
- sparse-UMKL: same topology criterion, QP with simplex constraint → some β = 0 (removes redundant kernels); tuning knn.
- Exact objectives from main article not read here (main text not attached) → for formulas, consult main paper.
- Downstream: KPCA = eigen-decomposition of centred meta-kernel; variance share = eigenvalue/Σ eigenvalues (supp calls it 'entropy preserved'). Also kernel SOM in paper.
- Variable importance: permute a variable (or variable group) across samples within one block, recompute that kernel, rebuild meta-kernel with original β, redo KPCA; Crone-Crosby distance between original and permuted projections on first ncomp axes = importance. Interprets axes in original variables despite kernel; ranking only, no p-values.

**Source:** Mariette2018-lf supp p.1-3, p.6, p.8-9; pkg source github.com/cran/mixKernel R/combine.kernels.R, R/kernels.R, R/kernel.pca.R, R/kernel.pca.permute.R (verified 2026-12-11)
