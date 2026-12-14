---
name: pca_use_case
description: When to pick (s)PCA — unsupervised exploration of one omics: major trends, sample clustering by condition, batch, variables driving variance; recommended first step per block before integration
metadata:
  type: stat-fact
---

- Single omics, unsupervised, exploratory; 1 dataset, no outcome.
- Questions: major trends/patterns? Do samples cluster by biological condition of interest? Which variables explain most variance (sPCA)?
- Recommended first step: PCA on each omics separately to see largest sources of variation (incl. batch) before any other mixOmics / integration model.
- sPCA when variable selection wanted. PCA components noisy → IPCA ([[ipca_use_case]]). Several studies, same variables → MINT PCA ([[mint_use_case]]).
- Case study: sPCA Multidrug (`multidrug` data).

**Source:** mixomics.org/methods/spca/, mixomics.org/getting-started/selecting-your-method/ (accessed 2026-12-10)
