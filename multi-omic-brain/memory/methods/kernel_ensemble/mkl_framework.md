---
name: mkl_framework
description: Multiple kernel learning — per-omics kernel (sample similarity) matrices combined into one kernel; integration in sample space, scales with n not p; kernel-choice sensitivity; variants rMKL-LPP, web-rMKL, pairwiseMKL, UMKL
metadata:
  type: stat-fact
---

Kernel methods map data to higher-dim feature space via φ; kernel matrix K_ij = k(x_i, x_j) = ⟨φ(x_i), φ(x_j)⟩ = pairwise sample similarity; only k needs defining (kernel trick).
MKL: one kernel per omics, combined (often weighted linear sum) into final kernel by minimising an objective; final kernel → downstream clustering, classification, dim. reduction.
- Shifts integration from heterogeneous feature spaces to unified sample space → handles heterogeneous data types, nonlinear.
- Compute scales with n, not p (shared property of sample-similarity methods, incl. [[snf_framework]], [[nemo_framework]], [[netdx_framework]]).
- Limits: sensitive to kernel choice + kernel parameters (e.g. RBF bandwidth); limited interpretability (feature contributions lost) unless kernels built per feature set ([[pimkl_framework]]).
Variants:
- rMKL-LPP (Speicher & Pfeifer 2015): regularised unsupervised MKL; linear kernel combination; objective = Locality Preserving Projections (preserve local neighbourhoods) → dim. reduction + cancer subtype clustering.
- rMKL-LPP detail: DR preserving similarity of each sample to its nearest neighbours (kernel-defined) → k-means on low-dim representation; allows several kernels per omic — multiple kernels per omic improved prognostic value, regularisation improved robustness (Speicher 2015, 5 TCGA cancers).
- rMKL-LPP software: not a public R package — tool available from authors on request (Table 1); Rappoport ran external binary with RBF kernels, gammas 10^seq(−6, 6, by = 3) × 1/(2n²) per omic; k set by the tool.
- web-rMKL (Röder 2019, NAR 47(W1):W605, doi 10.1093/nar/gkz422; web-rMKL.org): no-code web server for rMKL-LPP (dim. reduction + sample clustering) (verified 2026-12-10).
- Rappoport benchmark (10 TCGA cancers): rMKL-LPP most enriched clinical labels overall; outperformed all but MCCA/LRAcluster/MultiNMF on survival; gene-expression-only run beat its multi-omic run. Numbers (labels, k, runtime) → [[rappoport2018_clustering_benchmark_results]].
- pairwiseMKL (Cichonska 2018): time/memory-efficient MKL on pairwise kernels (drug × cell line) → drug response prediction.
- UMKL (Mariette & Villa-Vialaneix 2018, Bioinformatics 34(6):1009, doi 10.1093/bioinformatics/btx682): unsupervised MKL, convex weighted sum of per-omic kernels; 3 weightings STATIS-UMKL (consensus) / sparse-UMKL / full-UMKL (topology-preserving); R mixKernel → [[umkl_framework]], [[mixkernel_implementation]].
- Supervised pathway-level MKL: PIMKL → [[pimkl_use_case]].

**Source:** Baiao2025-kl p.3 (Table 1), p.4; academic.oup.com/nar/article/47/W1/W605/5494746 (verified 2026-12-10); Rappoport2018-mj p.3, p.6, p.11-14; repo github.com/Shamir-Lab/Multi-Omics-Cancer-Benchmark benchmark.R (verified 2026-12-11); Mariette2018-lf supp p.1, p.8-9; Paperpile metadata (DOI)
