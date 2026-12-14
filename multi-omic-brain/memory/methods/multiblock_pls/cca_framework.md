---
name: cca_framework
description: CCA objective — canonical vectors maximizing correlation between two blocks; p ≫ n makes it ill-defined; fixes = sparse CCA (L1) or regularised CCA (ridge / shrinkage); correlation vs PLS covariance
metadata:
  type: stat-fact
---

- CCA (Hotelling 1936): two blocks X1, X2 (M=2), same n samples. Find w1 ∈ R^{p1}, w2 ∈ R^{p2} maximising corr(X1 w1, X2 w2). w = canonical vectors; X w = canonical variables (scores) → downstream analysis. Further pairs orthogonal to previous. Linear only.
- Maximises correlation (PLS: covariance, [[pls_framework]]).
- Failure mode: p ≫ n or collinear → within-block covariance matrices singular, spurious perfect correlation → problem ill-defined, classical CCA not directly applicable.
- Fix 1, sparse CCA (L1-type penalties): Parkhomenko 2009; Witten & Tibshirani 2009 penalised matrix decomposition; Lin 2013 group sparse CCA; Lê Cao 2009.
- Fix 2, regularised CCA: ridge on covariance matrices (Vinod 1976 J Econometrics 4(2):147–166; Leurgans, Moyeed, Silverman 1993 JRSS B 55:725–740; Waaijenborg 2008 penalised CCA) or shrinkage (mixOmics: Strimmer formula, [[cca_implementation]]).
- >2 blocks generalisation → [[sgcca_rgcca_framework]].
- Clustering use: if data normal or log-concave, canonical variates can be used to cluster samples (Chaudhuri 2009, cited in Rappoport). Variants: probabilistic/Bayesian CCA, kernel CCA, DeepCCA (neural-network projections), structure-constrained sparse CCA (ssCCA, feature similarity e.g. microbiome phylogeny), count-data CCA (moment matching). >2 omics: MCCA (max sum of pairwise correlations), CCA-RLS, tensor CCA; RGCCA → [[sgcca_rgcca_framework]].

**Source:** Baiao2025-kl p.2; mixomics.org/methods/rcca/ (accessed 2026-12-10); Rappoport2018-mj p.7
