---
name: pls_use_case
description: When to pick (s)PLS — two datasets on same samples: agreement, model Y from X (regression mode) or symmetric (canonical mode), correlated variable subsets (sPLS); PLS1 vs PLS2
metadata:
  type: stat-fact
---

- 2 datasets, same samples (N-integration), 1 study.
- Questions: does info from both datasets agree and reflect biological condition? Treating Y as response, can Y be modelled from X? Which variable subsets are highly correlated and explain major variation across datasets (sPLS)?
- Supervised = regression mode (X predicts/explains Y). Unsupervised = canonical mode (both datasets symmetric).
- PLS1: single response variable; PLS2: multivariate response.
- Prefer over CCA when p ≫ n (no covariance inversion, [[pls_framework]]) and when variable selection wanted with 2 blocks.
- >2 blocks: block (s)PLS (regression), DIABLO (categorical outcome) ([[mixomics_method_selection]]).
- Case study: sPLS Liver Toxicity (PLS2); PLS1 in extended vignette. Site flags "Gastrulation Multiblock sPLS (Inappropriate data)" as failure case.

**Source:** mixomics.org/methods/spls/ (accessed 2026-12-10); Baiao2025-kl p.3
