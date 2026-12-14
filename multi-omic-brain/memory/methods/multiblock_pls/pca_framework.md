---
name: pca_framework
description: PCA/sPCA model — components maximizing variance via SVD (NIPALS when values missing); sPCA = sparse loadings via regularized low-rank approximation (Shen & Huang 2008)
metadata:
  type: stat-fact
---

- PCA: transforms high-dimensional data into principal components maximising variance. Computed by SVD on complete data, NIPALS when values missing (pkg docs, verified 2026-12-10).
- sPCA: sparsity on loadings → only key variables define each component. Shen & Huang 2008, sparse PCA via regularized low-rank matrix approximation, J Multivariate Analysis 99(6):1015–1034.
- Unsupervised, linear; variance-driven → dominant technical (batch) variation can dominate components (inference).
- Classic ref: Jolliffe 2002, Principal Component Analysis, Springer.

**Source:** mixomics.org/methods/spca/ (accessed 2026-12-10); pkg source github.com/mixOmicsTeam/mixOmics R/pca.R (verified 2026-12-10)
