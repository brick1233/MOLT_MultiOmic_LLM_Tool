---
name: pimkl_framework
description: PIMKL model — pathway-induced kernels K_p = X_p L_p X_p^T with normalized graph Laplacian; K = Σ w_p K_p, weights by EasyMKL; no feature selection inside kernels
metadata:
  type: stat-fact
---

MKL basics → [[mkl_framework]].
- Pathway p: X^p = submatrix of block restricted to pathway features. Kernel K_p = X^p L_p (X^p)^T (Gram matrix w/ pathway Laplacian).
- Normalized Laplacian: L_ij = 1 − w(i,j)/d_i if i = j and d_i ≠ 0; −w(i,j)/sqrt(d_i d_j) if i, j adjacent; 0 otherwise (d_i = degree, w = edge weight in interaction network).
- Final kernel K = Σ_p w_p K_p; w_p optimized by EasyMKL (Aiolli & Donini 2015) so combined kernel correlates with response.
- Limit: no variable selection within kernels → designed for homogeneous correlated gene sets; similarities on full heterogeneous blocks diluted by noise features, despite EasyMKL claim of robustness to "1000% additional noise features".
- Weights reflect feature-set importance but did not match single-omic performance well.

**Source:** Novoloaca2024-mq p.3, p.6, p.8
