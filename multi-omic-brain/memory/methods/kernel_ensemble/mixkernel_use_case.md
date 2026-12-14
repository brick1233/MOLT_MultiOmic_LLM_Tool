---
name: mixkernel_use_case
description: When mixKernel/UMKL — unsupervised exploratory multi-block integration via combined kernel + KPCA; heterogeneous types incl. dissimilarity-only data; which of STATIS/sparse/full-UMKL per question; not for supervised prediction
metadata:
  type: stat-fact
---

Question answered: what is the main sample structure seen jointly through all blocks, which blocks agree, and which variables drive the main axes? Unsupervised, N-integration (same samples), exploratory.
- Pick when: blocks of heterogeneous type (continuous, counts, compositional/abundance, phylogenetic, or only a dissimilarity available); want one joint ordination (KPCA) or kernel clustering/SOM on a meta-kernel; no outcome to supervise.
- Supervised alternative on same mixOmics stack → [[diablo_use_case]]; other unsupervised MKL member → rMKL-LPP ([[mkl_framework]]).
- Weighting choice by goal (authors' guidance):
  - STATIS-UMKL: overview + consensus; upweights mutually correlated kernels; use when analysis focuses on shared/correlated information. Its kernel-similarity matrix (cim.kernel) is a useful first look at which blocks agree.
  - sparse-UMKL: drops redundant kernels (weight 0), more even contribution of distinct 'images' of data; in TARA example kept 4/8 kernels.
  - full-UMKL: all kernels kept, upweights atypical kernels; prefer when analysis must use the whole material.
  **Modifiable:** method.
- Worked check on breast TCGA (mRNA, miRNA, CpG kernels): meta-kernel KPCA axis 1 ordered PAM50 subtypes LumA→Basal; authors state multi-omic KPCA separated subtypes better on axis 1 than single-omic KPCAs (data not shown → weak evidence). mRNA kernel most similar to others.
- Caveats: exploratory only (no inference, no prediction model); results depend on kernel choice per block and on kNN graph (sparse/full); permutation importance can be slow for expensive kernels (timings → [[mixkernel_implementation]]).

**Source:** Mariette2018-lf supp p.1, p.3, p.6-10
