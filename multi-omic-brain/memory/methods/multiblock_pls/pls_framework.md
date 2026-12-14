---
name: pls_framework
description: PLS objective — latent components maximizing covariance between two datasets; stabler than CCA when p ≫ n; sPLS lasso on loadings; regression vs canonical mode; multi-block PLS; backbone of mixOmics
metadata:
  type: stat-fact
---

- PLS (Projection to Latent Structures / Partial Least Squares): latent components maximising covariance (not correlation) between X and Y components.
- Covariance → more stable than CCA when p ≫ n: no inversion of within-block covariance matrices (Baiao2025-kl; CCA failure → [[cca_framework]]).
- sPLS: lasso penalisation on loading vectors → selects most important variables per dataset.
- Regression mode: asymmetric, X explains Y. Canonical mode: symmetric. Modes differ in deflation of Y (detail not on fetched page).
- Multi-block PLS for >2 datasets (Li 2012 multi-layer regulatory modules); many PLS variants optimise different objectives/constraints — review Boulesteix & Strimmer 2007.
- Backbone of most mixOmics methods (PLS-DA, block PLS, DIABLO, MINT).
- Linear; needs matched samples.
- Refs: Wold H 1966 (NIPALS/iterative LS); Wold, Sjöström, Eriksson 2001 Chemometr Intell Lab Syst 58(2); Tenenhaus 1998; Lê Cao et al. 2008 SAGMB 7:35 (sPLS); Lê Cao et al. 2009 BMC Bioinformatics 10:34 (sparse canonical).

**Source:** mixomics.org/methods/spls/ (accessed 2026-12-10); Baiao2025-kl p.3
