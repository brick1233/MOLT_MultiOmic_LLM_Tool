---
name: snf_framework
description: Similarity Network Fusion — per-omic patient similarity networks fused by iterative message passing, spectral clustering for subtypes; scales with n; Euclidean/hyperparameter sensitivity; SNFtool workflow
metadata:
  type: stat-fact
---

SNF (Wang 2014): per omics build patient similarity network (nodes = samples, edges = similarity); iteratively fuse into one network via nonlinear message passing (each network updated using others until convergence) → shared patterns; then spectral clustering → subtypes.
- Use: unsupervised subtyping, matched samples, no priors. Applied to several diseases (Baiao refs [91–94]; COPD, TNBC, neuroblastoma, ageing = from reference list, not p.4 text). Partial/unmatched samples → [[nemo_framework]].
- Compute depends on n not p (as MKL, [[mkl_framework]]).
- Limits: does not distinguish data types; Euclidean distance may miss complex omics relationships; sensitive to similarity metric + hyperparameters (needs tuning).
- Extensions/deep adaptations: integrative network fusion, MoGCN, SNF + deep learning.
R `SNFtool` (pkg docs, verified 2026-12-10):
```r
D  <- dist2(X, X)                       # per omic
W  <- affinityMatrix(D, K = 20, sigma = 0.5)   # first formal arg named `diff`; defaults K=20, sigma=0.5
Wf <- SNF(list(W1, W2), K = 20, t = 20)       # defaults K=20, t=20
estimateNumberOfClustersGivenGraph(Wf, NUMC = 2:5)
cl <- spectralClustering(Wf, K = n_clusters, type = 3)  # K = number of clusters
```
- Pitfall: signature is `spectralClustering(affinity, K, type = 3)` (K = number of clusters), not `spectralClustering(W, C)` (earlier draft error, corrected).
- Message passing detail: per omic full transition matrix P^(m) (row-normalised W, self weight 1/2) and kNN-sparse S^(m); update P_{q+1}^(m) = S^(m) · (Σ_{k≠m} P_q^(k)/(M−1)) · S^(m)^t → converges to one fused network → spectral clustering.
- Rappoport benchmark settings (repo): no variance filter; z-score features; `affinityMatrix(dist2(X,X), K, 0.5)` with K = round(n/10) neighbours, `SNF(Wlist, K, 30)` (t = 30); k = `estimateNumberOfClustersGivenGraph(W, 2:15)[[3]]` then `spectralClustering(W, k)`. **Modifiable:** K (n/10 heuristic vs default 20), t, sigma (3rd arg of affinityMatrix; variable named `alpha` in SNFtool examples), k range. Runtime + clusters chosen → [[rappoport2018_clustering_benchmark_results]].

**Source:** Baiao2025-kl p.3 (Table 1), p.4; github.com/cran/SNFtool R/dist2.R, R/affinityMatrix.R, R/SNF.R, R/spectralClustering.r, R/estimateNumberOfClustersGivenGraph.R (pkg docs, verified 2026-12-10); Rappoport2018-mj p.6, p.11-13; repo github.com/Shamir-Lab/Multi-Omics-Cancer-Benchmark benchmark.R (verified 2026-12-11)
