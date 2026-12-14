---
name: kernel_family_use_case
description: When/why multiple kernel learning family (rMKL-LPP, web-rMKL, pairwiseMKL, PIMKL, mixKernel/UMKL) — nonlinear integration in sample-similarity space, heterogeneous data types, cost scales with n; unsupervised vs supervised members; avoid when feature-level biomarkers needed or kernel choice can't be justified
metadata:
  type: stat-fact
---

Question answered: how similar are patients when all omics are combined, allowing nonlinear relations → patient similarity, subtyping, prediction. Integration moves from heterogeneous feature spaces to one sample space ([[mkl_framework]]); Baiao groups kernel + network methods as flexible sample-similarity strategy for heterogeneous datasets (p.5, p.11). Strengths/limits table → [[method_family_strengths_limitations]].
- Pick family when: linear models (correlation/MF) judged too restrictive; data types heterogeneous; p ≫ n (cost scales with n, not p → [[mkl_framework]]).
- Member by goal:
  - Unsupervised exploratory integration in R (meta-kernel → kernel PCA + permutation variable importance; any data type incl. dissimilarity-only blocks) → mixKernel ([[mixkernel_use_case]]).
  - Unsupervised dim. reduction + subtype clustering → rMKL-LPP; no-code option web-rMKL ([[mkl_framework]]).
  - Drug × cell-line response prediction → pairwiseMKL ([[mkl_framework]]).
  - Supervised classification + pathway-level interpretation → PIMKL ([[pimkl_use_case]]).
- Avoid / caution when:
  - Need feature-level biomarkers/loadings: feature contributions lost in kernel, unless kernels built per feature set ([[pimkl_framework]]); mixKernel partly offsets via per-variable/per-group permutation importance (ranking only, [[umkl_framework]]).
  - Kernel type/parameters (e.g. RBF bandwidth) cannot be justified or tuned — results sensitive to them ([[mkl_framework]]).
  - Supervised, few discriminant features among noise: PIMKL tied lowest reference-sim MCC in Novoloaca benchmark ([[supervised_benchmark_verdict]]); prefer DIABLO/SIDA/RF there ([[supervised_integration_method_selection_guideline]]).
- Graph-based relative of the same sample-space idea → [[similarity_network_family_use_case]].

**Source:** Baiao2025-kl p.3–5, p.11 (Table 1); Novoloaca2024-mq p.6–8 (via linked atoms); member-by-goal mapping = synthesis of linked atoms; Mariette2018-lf supp p.1, p.9
