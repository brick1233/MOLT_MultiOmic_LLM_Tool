---
name: icluster_framework
description: iCluster joint Gaussian latent variable model (EM, k-means on F) for subtypes; variants iClusterPlus (mixed distributions), iClusterBayes, LRAcluster, moCluster; iClusterPlus/mogsa pointers
metadata:
  type: stat-fact
---

Probabilistic MF motive: plain MF weak on missing data, no uncertainty; probabilistic MF adds uncertainty estimates + flexible regularisation.
iCluster (Shen 2009): X_i = F W_i + E_i; shared latent F ∈ R^{n×k}, omic weights W_i ∈ R^{k×p_i}; E_i and F assumed normal. Latent estimated by expectation-maximisation; clusters = k-means on F. Purpose: latent cancer subtypes. Unsupervised; matched samples; continuous Gaussian data.
Variants:
- iClusterPlus (Mo 2013): different distributions (binary, count, categorical, continuous) for discrete omics; criticised as computationally intensive.
- iClusterBayes (Mo 2018): fully Bayesian → better stability + computational efficiency.
- LRAcluster (Wu 2015): low-rank probabilistic approximation for continuous + categorical; more efficient latent estimation.
- moCluster (Meng 2016): modified consensus PCA for latent estimation → more stable/efficient than iCluster EM.
Packages (pkg docs, verified 2026-12-10):
- Bioconductor `iClusterPlus` 1.50.0: `iClusterPlus(dt1..dt4, type = c("gaussian","binomial","poisson","multinomial"), K, lambda)` — max 4 data types; K = number of eigen features → number of clusters = K+1. Tune: `tune.iClusterPlus(cpus = 8, dt1, ..., type, K, ...)`.
- `iClusterBayes`: up to 6 data types (dt1..dt6); type only "gaussian","binomial","poisson" (no multinomial).
- moCluster: Bioconductor `mogsa` 1.48.0 `mbpca(x, ncomp, method, k = "all", center = TRUE, scale = FALSE, ...)`.
- Runtime grows fast with number of features → feature selection essential before iCluster (Shen 2009 used genes on 1–2 chromosomes only). iCluster = early integration in disguise: stack W_i → X^t = WZ + ε.
- iClusterPlus models: numeric x_ijm = γ_jm + δ_jm·z_i + ε (normal); categorical = multinomial logit on z_i; sparsity penalty; Monte-Carlo Newton–Raphson estimation. iClusterBayes replaces penalty with full Bayesian regularisation → no lambda tuning → faster.
- LRAcluster objective: −log-likelihood (Gaussian/count/binary per feature, driven by latent Θ) + μ·‖Θ‖* (nuclear norm → low rank); convex → global optimum; k-means on Θ. R implementation exists (Table 1); package call/args unverified (CRAN mirror not found 2026-12-11).
- Rappoport benchmark settings: `iClusterPlus::tune.iClusterBayes`, K = 1:14, all-Gaussian types, pick solution with max deviance ratio (`which.max(dev.ratios)`); ~72 min/dataset on 15-node cluster; chose only ~2.2 clusters on average → [[rappoport2018_clustering_benchmark_results]]. **Modifiable:** K range, selection criterion.
- Cantini benchmark used the CRAN `iCluster` 2.1 call `iCluster2(lapply(omics, t), k = num.factors + 1)` (samples × features). Factors = `t(fit$expZ)`. CRAN availability of `iCluster` today unverified → use Bioconductor `iClusterPlus` (above).
- Performance: 2nd best for simulated clustering, but variable at 5 and 10 clusters. Worst on single-cell (C-index 0.25). Top-3 for GO and Hallmark metagene enrichment in 3/10 cancers.

**Source:** Baiao2025-kl p.4; github.com/bioc/iClusterPlus man/iClusterPlus.Rd, R/tune.iClusterPlus.R, R/iClusterBayes.R; github.com/bioc/mogsa R/mbpca.R (pkg docs, verified 2026-12-10); Rappoport2018-mj p.2, p.9, p.11-13; repo github.com/Shamir-Lab/Multi-Omics-Cancer-Benchmark benchmark.R (verified 2026-12-11); Cantini2021-zy p.5, p.8, p.10, p.12; momix scripts/runfactorization.R
