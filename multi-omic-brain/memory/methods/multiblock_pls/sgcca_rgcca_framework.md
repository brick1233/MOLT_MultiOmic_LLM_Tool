---
name: sgcca_rgcca_framework
description: sGCCA/rGCCA objective — design-weighted sum of covariances between block components for >2 blocks, L2=1 + L1 sparsity (sGCCA) or shrinkage tau (rGCCA), design matrix C, deflation, common-variation assumption; basis of DIABLO
metadata:
  type: stat-fact
---

Generalised CCA (Tenenhaus & Tenenhaus 2011 rGCCA, 2014 sGCCA): extends CCA ([[cca_framework]]) to M > 2 blocks; multivariate dimension reduction selecting co-expressed (correlated) variables across blocks. Unsupervised; supervised extension = DIABLO ([[diablo_framework]]).

Objective (Singh2019-wx) per dimension h = 1..H, Q normalized, centered, scaled blocks X^(q) (N × P_q, same N samples):
max over a_h^(1..Q) of sum_{i,j=1, i!=j}^{Q} c_ij * cov(X_h^(i) a_h^(i), X_h^(j) a_h^(j))
s.t. ||a_h^(q)||_2 = 1 and ||a_h^(q)||_1 <= lambda^(q), all q.
- a_h^(q) = loading vector; t_h^(q) = X_h^(q) a_h^(q) = component score.
- C = {c_ij}: Q × Q design matrix; 0 = blocks not connected, 1 = fully connected.
- lambda^(q) >= 0 controls shrinkage → number of non-zero coefficients (LASSO-like L1) → feature selection, handles p ≫ n (sGCCA).
- rGCCA: regularisation = shrinkage between correlation and covariance criteria (Baiao2025-kl).
- Components scaled internally → effectively maximizes correlation; Singh keeps term "covariance".
- Deflation: fit h=1 on X_1^(q)=X^(q); residuals X_2^(q) = X_1^(q) - t_1^(q) a_1^(q)' (as printed in Singh paper); repeat until enough dimensions.
- Solved by monotonically convergent algorithm.
- Assumption: major source of COMMON biological variation captured by first component set; dataset-specific unwanted heterogeneity assumed not to impact model.
- Linear; matched samples.

**Source:** Singh2019-wx p.2; supp p.8; Baiao2025-kl p.2
